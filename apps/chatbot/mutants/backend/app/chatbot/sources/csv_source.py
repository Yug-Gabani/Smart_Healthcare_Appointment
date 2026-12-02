import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Mapping

from backend.app.chatbot.sources.contracts import EvidenceRecord, SourceRequest
from backend.app.chatbot.sources.matching import is_doctor_specific_fee_request
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class CsvSchemaError(ValueError):
    """The configured mapping does not match a CSV header."""
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@dataclass
class CsvKnowledgeSource:
    source_id: str
    path: str
    field_mapping: Mapping[str, str]
    category: str = "doctor_service_lookup"
    title: str = "Configured PulseCare CSV records"
    top_k: int = 5

    @classmethod
    @_mutmut_mutated(mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut, is_classmethod = True)
    def from_config(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_orig(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_1(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = None
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_2(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get(None)
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_3(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("XXsource_idXX")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_4(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("SOURCE_ID")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_5(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = None
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_6(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get(None)
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_7(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("XXpathXX")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_8(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("PATH")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_9(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = None
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_10(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get(None)
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_11(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("XXfield_mappingXX")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_12(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("FIELD_MAPPING")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_13(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = None
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_14(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get(None, "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_15(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", None)
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_16(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_17(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", )
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_18(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("XXcategoryXX", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_19(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("CATEGORY", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_20(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "XXdoctor_service_lookupXX")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_21(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "DOCTOR_SERVICE_LOOKUP")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_22(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) and not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_23(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_24(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_25(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) and not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_26(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_27(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_28(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping and not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_29(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) and not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_30(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_31(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_32(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_33(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            None
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_34(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) or v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_35(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) or isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_36(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = None
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_37(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(None, re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_38(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", None)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_39(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_40(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", )
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_41(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"XXpatient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|passwordXX", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_42(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"PATIENT|APPOINTMENT|MEDICAL_RECORD|HEALTH_RECORD|EMAIL|PHONE|ADDRESS|BIRTH|SSN|TOKEN|PASSWORD", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_43(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(None):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_44(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(None) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_45(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError(None)
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_46(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("XXCSV source mappings cannot include patient or credential fieldsXX")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_47(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("csv source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_48(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV SOURCE MAPPINGS CANNOT INCLUDE PATIENT OR CREDENTIAL FIELDS")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_49(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category == "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_50(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "XXdoctor_service_lookupXX":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_51(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "DOCTOR_SERVICE_LOOKUP":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_52(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(None, path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_53(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), None, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_54(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, None, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_55(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, None)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_56(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(path, mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_57(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), mapping, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_58(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, category)

    @classmethod
    def xǁCsvKnowledgeSourceǁfrom_config__mutmut_59(cls, config: Dict[str, Any]) -> "CsvKnowledgeSource":
        source_id = config.get("source_id")
        path = config.get("path")
        mapping = config.get("field_mapping")
        category = config.get("category", "doctor_service_lookup")
        if not isinstance(source_id, str) or not source_id.strip():
            raise ValueError("source_id is required")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("path is required")
        if not isinstance(mapping, dict) or not mapping or not all(
            isinstance(k, str) and isinstance(v, str) and v for k, v in mapping.items()
        ):
            raise ValueError("field_mapping must map canonical fields to CSV headers")
        sensitive_field = re.compile(r"patient|appointment|medical_record|health_record|email|phone|address|birth|ssn|token|password", re.IGNORECASE)
        if any(sensitive_field.search(key) for key in mapping):
            raise ValueError("CSV source mappings cannot include patient or credential fields")
        if category != "doctor_service_lookup":
            raise ValueError("CSV sources are limited to public doctor/service information")
        return cls(source_id.strip(), path, mapping, )

    @_mutmut_mutated(mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut)
    async def retrieve(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_orig(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_1(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_2(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = None
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_3(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(None)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_4(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_5(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_6(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size >= 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_7(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 / 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_8(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 / 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_9(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 11 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_10(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1025 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_11(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1025:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_12(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open(None, encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_13(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding=None, newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_14(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline=None) as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_15(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_16(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_17(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", ) as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_18(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("XXrXX", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_19(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("R", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_20(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="XXutf-8-sigXX", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_21(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="UTF-8-SIG", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_22(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="XXXX") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_23(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = None
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_24(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(None)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_25(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = None
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_26(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames and []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_27(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_28(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = None
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_29(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(None)
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_30(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) + set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_31(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(None) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_32(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(None))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_33(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError(None)
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_34(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("XXconfigured CSV mapping does not match file headersXX")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_35(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured csv mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_36(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("CONFIGURED CSV MAPPING DOES NOT MATCH FILE HEADERS")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_37(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = None
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_38(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(None):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_39(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number > 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_40(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50001:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_41(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(None)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_42(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = None
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_43(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(None, request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_44(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", None) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_45(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_46(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", ) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_47(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"XX[\w]+XX", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_48(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.upper()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_49(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) >= 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_50(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 3]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_51(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = None
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_52(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = None
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_53(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(None, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_54(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, None)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_55(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_56(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, )
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_57(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question or not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_58(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_59(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get(None):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_60(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("XXdoctor_nameXX"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_61(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("DOCTOR_NAME"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_62(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(None):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_63(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = None
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_64(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) and "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_65(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(None) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_66(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "XXXX").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_67(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = None
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_68(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get(None)
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_69(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("XXdoctor_nameXX")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_70(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("DOCTOR_NAME")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_71(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = None
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_72(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get(None, "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_73(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", None)
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_74(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_75(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", )
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_76(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("XXdoctor_nameXX", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_77(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("DOCTOR_NAME", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_78(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "XXXX")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_79(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name and requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_80(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_81(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.upper() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_82(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_83(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.upper():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_84(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    break
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_85(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = None
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_86(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).upper()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_87(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(None).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_88(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = "XX XX".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_89(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = None
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_90(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(None)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_91(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term not in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_92(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append(None)
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_93(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=None)

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_94(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: None)

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_95(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (+item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_96(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[1], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_97(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[2]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_98(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = None
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_99(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(None, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_100(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, None)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_101(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_102(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, )]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_103(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = None
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_104(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace(None, ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_105(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', None).title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_106(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace(' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_107(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ).title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_108(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('XX_XX', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_109(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', 'XX XX').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_110(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_111(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(None)
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_112(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=None,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_113(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=None,
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_114(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=None,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_115(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section=None,
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_116(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content=None,
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_117(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=None,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_118(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata=None,
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_119(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_120(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_121(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_122(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_123(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_124(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_125(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_126(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index - 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_127(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 2}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_128(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="XXConfigured structured recordXX",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_129(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_130(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="CONFIGURED STRUCTURED RECORD",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_131(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(None),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_132(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="XX; XX".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_133(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"XXevidence_kindXX": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_134(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"EVIDENCE_KIND": "structured_record", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_135(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "XXstructured_recordXX", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_136(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "STRUCTURED_RECORD", "fields": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_137(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "XXfieldsXX": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_138(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "FIELDS": values, "match_score": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_139(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "XXmatch_scoreXX": score},
            ))
        return records

    async def xǁCsvKnowledgeSourceǁretrieve__mutmut_140(self, request: SourceRequest) -> List[EvidenceRecord]:
        if self.category not in request.routes:
            return []
        source_path = Path(self.path)
        if not source_path.is_absolute():
            source_path = Path(__file__).resolve().parents[4] / source_path
        if not source_path.is_file():
            return []  # Optional sources can be configured before data arrives.
        if source_path.stat().st_size > 10 * 1024 * 1024:
            raise CsvSchemaError("configured CSV exceeds the supported size limit")

        with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            headers = reader.fieldnames or []
            if not headers:
                return []  # Empty file with no header is an available empty source.
            missing_headers = sorted(set(self.field_mapping.values()) - set(headers))
            if missing_headers:
                # Do not include actual headers/paths in errors or user-facing output.
                raise CsvSchemaError("configured CSV mapping does not match file headers")
            rows = []
            for row_number, row in enumerate(reader):
                if row_number >= 50000:
                    raise CsvSchemaError("configured CSV exceeds the supported row limit")
                rows.append(row)

        terms = [term for term in re.findall(r"[\w]+", request.query.lower()) if len(term) > 2]
        matches = []
        doctor_fee_question = is_doctor_specific_fee_request(request.query, request.entities)
        if doctor_fee_question and not request.entities.get("doctor_name"):
            return []
        for index, row in enumerate(rows):
            values = {
                canonical: (row.get(column) or "").strip()
                for canonical, column in self.field_mapping.items()
            }
            requested_doctor = request.entities.get("doctor_name")
            if doctor_fee_question:
                # A fee or service row cannot stand in for the named doctor's
                # own record. CSV mappings must explicitly identify doctor_name.
                doctor_name = values.get("doctor_name", "")
                if not doctor_name or requested_doctor.lower() not in doctor_name.lower():
                    continue
            searchable = " ".join(values.values()).lower()
            score = sum(term in searchable for term in terms)
            if score:
                matches.append((score, index, values))
        matches.sort(key=lambda item: (-item[0], item[1]))

        records = []
        for score, index, values in matches[: min(request.limit, self.top_k)]:
            facts = [f"{name.replace('_', ' ').title()}: {value}" for name, value in values.items() if value]
            if not facts:
                continue
            records.append(EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{index + 1}",
                title=self.title,
                section="Configured structured record",
                content="; ".join(facts),
                category=self.category,
                metadata={"evidence_kind": "structured_record", "fields": values, "MATCH_SCORE": score},
            ))
        return records

mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_1'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_2'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_3'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_4'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_5'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_6'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_7'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_8'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_9'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_10'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_11'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_12'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_13'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_14'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_15'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_16'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_17'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_18'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_19'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_20'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_21'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_22'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_23'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_24'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_25'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_26'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_27'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_28'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_29'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_30'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_31'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_31') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_32'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_32') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_33'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_33') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_34'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_34') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_35'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_35') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_36'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_36') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_37'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_37') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_38'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_38') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_39'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_39') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_40'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_40') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_41'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_41') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_42'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_42') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_43'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_43') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_44'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_44') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_45'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_45') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_46'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_46') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_47'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_47') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_48'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_48') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_49'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_49') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_50'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_50') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_51'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_51') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_52'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_52') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_53'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_53') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_54'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_54') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_55'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_55') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_56'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_56') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_57'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_57') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_58'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_58') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁfrom_config__mutmut['xǁCsvKnowledgeSourceǁfrom_config__mutmut_59'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁfrom_config__mutmut_59') # type: ignore # mutmut generated

mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_1'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_2'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_3'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_4'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_5'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_6'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_7'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_8'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_9'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_10'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_11'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_12'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_13'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_14'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_15'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_16'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_17'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_18'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_19'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_20'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_21'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_22'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_23'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_24'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_25'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_26'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_27'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_28'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_29'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_30'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_31'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_31') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_32'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_32') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_33'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_33') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_34'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_34') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_35'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_35') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_36'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_36') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_37'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_37') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_38'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_38') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_39'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_39') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_40'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_40') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_41'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_41') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_42'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_42') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_43'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_43') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_44'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_44') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_45'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_45') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_46'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_46') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_47'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_47') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_48'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_48') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_49'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_49') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_50'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_50') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_51'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_51') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_52'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_52') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_53'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_53') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_54'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_54') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_55'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_55') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_56'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_56') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_57'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_57') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_58'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_58') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_59'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_59') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_60'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_60') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_61'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_61') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_62'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_62') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_63'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_63') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_64'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_64') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_65'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_65') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_66'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_66') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_67'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_67') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_68'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_68') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_69'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_69') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_70'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_70') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_71'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_71') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_72'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_72') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_73'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_73') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_74'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_74') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_75'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_75') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_76'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_76') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_77'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_77') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_78'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_78') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_79'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_79') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_80'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_80') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_81'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_81') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_82'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_82') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_83'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_83') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_84'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_84') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_85'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_85') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_86'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_86') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_87'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_87') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_88'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_88') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_89'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_89') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_90'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_90') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_91'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_91') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_92'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_92') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_93'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_93') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_94'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_94') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_95'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_95') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_96'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_96') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_97'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_97') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_98'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_98') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_99'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_99') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_100'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_100') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_101'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_101') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_102'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_102') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_103'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_103') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_104'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_104') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_105'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_105') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_106'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_106') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_107'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_107') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_108'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_108') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_109'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_109') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_110'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_110') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_111'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_111') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_112'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_112') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_113'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_113') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_114'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_114') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_115'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_115') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_116'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_116') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_117'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_117') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_118'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_118') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_119'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_119') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_120'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_120') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_121'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_121') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_122'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_122') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_123'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_123') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_124'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_124') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_125'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_125') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_126'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_126') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_127'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_127') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_128'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_128') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_129'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_129') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_130'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_130') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_131'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_131') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_132'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_132') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_133'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_133') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_134'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_134') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_135'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_135') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_136'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_136') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_137'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_137') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_138'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_138') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_139'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_139') # type: ignore # mutmut generated
mutants_xǁCsvKnowledgeSourceǁretrieve__mutmut['xǁCsvKnowledgeSourceǁretrieve__mutmut_140'] = _mutmut_get_class_attribute(CsvKnowledgeSource, 'xǁCsvKnowledgeSourceǁretrieve__mutmut_140') # type: ignore # mutmut generated

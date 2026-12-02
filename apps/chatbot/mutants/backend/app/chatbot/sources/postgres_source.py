import asyncio
import re
from typing import List

from backend.app.chatbot.sources.contracts import EvidenceRecord, SourceRequest
from backend.app.chatbot.sources.matching import is_doctor_specific_fee_request
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class PostgresToolKnowledgeSource:
    """Public clinic data adapter backed by existing parameterized ORM tools."""

    source_id = "pulsecare-postgres-public"

    @_mutmut_mutated(mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut)
    async def retrieve(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_orig(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_1(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes and request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_2(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "XXdoctor_service_lookupXX" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_3(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "DOCTOR_SERVICE_LOOKUP" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_4(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_5(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is not None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_6(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = None
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_7(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.upper()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_8(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = None
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_9(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = None
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_10(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(None, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_11(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, None)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_12(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_13(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, )
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_14(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question or not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_15(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_16(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get(None):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_17(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("XXdoctor_nameXX"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_18(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("DOCTOR_NAME"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_19(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = None
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_20(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question or bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_21(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_22(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(None)
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_23(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            None, query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_24(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", None
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_25(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_26(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_27(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"XX\b(services?|screening|eeg)\bXX", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_28(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(SERVICES?|SCREENING|EEG)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_29(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = None
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_30(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) and bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_31(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(None) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_32(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") and entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_33(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get(None) or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_34(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("XXdoctor_nameXX") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_35(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("DOCTOR_NAME") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_36(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get(None)) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_37(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("XXspecialtyXX")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_38(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("SPECIALTY")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_39(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(None)
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_40(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            None, query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_41(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", None
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_42(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_43(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_44(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = None
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_45(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = None
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_46(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(None, timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_47(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=None)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_48(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_49(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), )
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_50(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=None,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_51(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=None,
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_52(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=None,
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_53(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=None,
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_54(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_55(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_56(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_57(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_58(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get(None),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_59(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("XXspecialtyXX"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_60(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("SPECIALTY"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_61(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get(None),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_62(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("XXdoctor_nameXX"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_63(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("DOCTOR_NAME"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_64(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get(None),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_65(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("XXday_of_weekXX"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_66(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("DAY_OF_WEEK"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_67(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=7.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_68(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get(None, []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_69(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", None):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_70(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get([]):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_71(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", ):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_72(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("XXdoctorsXX", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_73(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("DOCTORS", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_74(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = None
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_75(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    None
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_76(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "XX; XX".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_77(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(None)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_78(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(None)
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_79(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=None,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_80(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=None,
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_81(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=None,
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_82(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section=None,
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_83(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=None,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_84(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category=None,
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_85(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url=None,
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_86(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata=None,
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_87(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_88(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_89(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_90(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_91(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_92(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_93(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_94(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_95(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['XXdoctor_idXX']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_96(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['DOCTOR_ID']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_97(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get(None, "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_98(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", None),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_99(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_100(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", ),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_101(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("XXnameXX", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_102(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("NAME", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_103(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "XXPulseCare doctorXX"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_104(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "pulsecare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_105(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PULSECARE DOCTOR"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_106(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="XXDoctor directoryXX",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_107(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_108(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="DOCTOR DIRECTORY",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_109(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="XXdoctor_service_lookupXX",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_110(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="DOCTOR_SERVICE_LOOKUP",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_111(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="XX/doctorsXX",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_112(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/DOCTORS",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_113(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"XXevidence_kindXX": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_114(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"EVIDENCE_KIND": "structured_record", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_115(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "XXstructured_recordXX", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_116(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "STRUCTURED_RECORD", "record_type": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_117(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "XXrecord_typeXX": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_118(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "RECORD_TYPE": "doctor", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_119(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "XXdoctorXX", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_120(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "DOCTOR", "fields": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_121(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "XXfieldsXX": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

    async def xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_122(self, request: SourceRequest) -> List[EvidenceRecord]:
        if "doctor_service_lookup" not in request.routes or request.db is None:
            return []
        from backend.app.chatbot.tools.doctor_tools import search_doctors
        from backend.app.chatbot.tools.service_tools import list_services

        query = request.query.lower()
        entities = request.entities
        doctor_fee_question = is_doctor_specific_fee_request(query, entities)
        if doctor_fee_question and not entities.get("doctor_name"):
            # We know the requested fact is doctor-specific, but do not have a
            # reliable doctor entity to query. Returning no evidence is safer
            # than listing every doctor or substituting a service fee.
            return []
        wants_services = not doctor_fee_question and bool(re.search(
            r"\b(services?|screening|eeg)\b", query
        ))
        wants_doctors = bool(entities.get("doctor_name") or entities.get("specialty")) or bool(re.search(
            r"\b(doctor|dr\.?|physician|specialist|cardiologist|neurologist|pediatrician)\b", query
        ))
        output: List[EvidenceRecord] = []
        if wants_doctors:
            result = await asyncio.wait_for(search_doctors(
                db=request.db,
                specialty=entities.get("specialty"),
                name=entities.get("doctor_name"),
                day_of_week=entities.get("day_of_week"),
            ), timeout=6.0)
            for item in result.get("doctors", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Doctor"), ("specialty", "Specialty"),
                        ("qualifications", "Qualifications"), ("consultation_fee", "Consultation fee"),
                        ("available_days", "Available days"), ("hours", "Hours"), ("room", "Location"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"doctor:{item['doctor_id']}",
                    title=item.get("name", "PulseCare doctor"),
                    section="Doctor directory",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/doctors",
                    metadata={"evidence_kind": "structured_record", "record_type": "doctor", "FIELDS": item},
                ))
        if wants_services:
            result = await asyncio.wait_for(
                list_services(db=request.db, department=entities.get("specialty")),
                timeout=6.0,
            )
            for item in result.get("services", []):
                content = "; ".join(
                    f"{label}: {item[key]}" for key, label in (
                        ("name", "Service"), ("department", "Department"), ("base_fee", "Fee"),
                        ("duration", "Duration"), ("description", "Details"),
                    ) if item.get(key)
                )
                output.append(EvidenceRecord(
                    source_id=self.source_id,
                    record_id=f"service:{item['service_id']}",
                    title=item.get("name", "PulseCare service"),
                    section="Medical services catalog",
                    content=content,
                    category="doctor_service_lookup",
                    source_url="/services",
                    metadata={"evidence_kind": "structured_record", "record_type": "service", "fields": item},
                ))
        return output

mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_1'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_1') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_2'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_2') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_3'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_3') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_4'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_4') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_5'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_5') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_6'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_6') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_7'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_7') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_8'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_8') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_9'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_9') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_10'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_10') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_11'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_11') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_12'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_12') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_13'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_13') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_14'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_14') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_15'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_15') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_16'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_16') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_17'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_17') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_18'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_18') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_19'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_19') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_20'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_20') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_21'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_21') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_22'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_22') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_23'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_23') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_24'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_24') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_25'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_25') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_26'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_26') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_27'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_27') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_28'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_28') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_29'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_29') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_30'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_30') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_31'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_31') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_32'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_32') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_33'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_33') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_34'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_34') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_35'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_35') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_36'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_36') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_37'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_37') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_38'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_38') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_39'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_39') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_40'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_40') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_41'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_41') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_42'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_42') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_43'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_43') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_44'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_44') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_45'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_45') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_46'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_46') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_47'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_47') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_48'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_48') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_49'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_49') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_50'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_50') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_51'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_51') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_52'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_52') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_53'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_53') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_54'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_54') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_55'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_55') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_56'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_56') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_57'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_57') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_58'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_58') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_59'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_59') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_60'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_60') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_61'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_61') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_62'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_62') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_63'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_63') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_64'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_64') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_65'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_65') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_66'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_66') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_67'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_67') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_68'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_68') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_69'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_69') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_70'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_70') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_71'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_71') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_72'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_72') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_73'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_73') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_74'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_74') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_75'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_75') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_76'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_76') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_77'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_77') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_78'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_78') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_79'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_79') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_80'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_80') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_81'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_81') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_82'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_82') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_83'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_83') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_84'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_84') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_85'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_85') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_86'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_86') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_87'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_87') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_88'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_88') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_89'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_89') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_90'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_90') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_91'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_91') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_92'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_92') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_93'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_93') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_94'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_94') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_95'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_95') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_96'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_96') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_97'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_97') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_98'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_98') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_99'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_99') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_100'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_100') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_101'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_101') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_102'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_102') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_103'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_103') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_104'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_104') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_105'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_105') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_106'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_106') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_107'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_107') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_108'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_108') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_109'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_109') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_110'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_110') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_111'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_111') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_112'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_112') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_113'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_113') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_114'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_114') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_115'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_115') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_116'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_116') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_117'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_117') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_118'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_118') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_119'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_119') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_120'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_120') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_121'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_121') # type: ignore # mutmut generated
mutants_xǁPostgresToolKnowledgeSourceǁretrieve__mutmut['xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_122'] = _mutmut_get_class_attribute(PostgresToolKnowledgeSource, 'xǁPostgresToolKnowledgeSourceǁretrieve__mutmut_122') # type: ignore # mutmut generated

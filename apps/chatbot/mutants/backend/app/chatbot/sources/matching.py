"""Shared request checks that keep doctor fees separate from service pricing."""

import re
from typing import Any, Mapping
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_is_doctor_specific_fee_request__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_is_doctor_specific_fee_request__mutmut)
def is_doctor_specific_fee_request(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_orig(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_1(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get(None):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_2(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("XXdoctor_nameXX"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_3(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("DOCTOR_NAME"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_4(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return False
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_5(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = None
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_6(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(None)
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_7(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(None, query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_8(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", None, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_9(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, None))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_10(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_11(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_12(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, ))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_13(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"XX\b(fee|fees|cost|costs|price|prices|consultation)\bXX", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_14(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(FEE|FEES|COST|COSTS|PRICE|PRICES|CONSULTATION)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_15(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_16(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return True
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_17(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(None, query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_18(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", None, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_19(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, None):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_20(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_21(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_22(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, ):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_23(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"XX\b(?:dr\.?|doctor|physician|specialist)\bXX", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_24(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:DR\.?|DOCTOR|PHYSICIAN|SPECIALIST)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_25(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(None, query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_26(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", None, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_27(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, None):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_28(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_29(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_30(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, ):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_31(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"XX\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\bXX", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_32(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:HIS|HER|THEIR)\b.{0,50}\b(?:FEE|FEES|COST|COSTS|PRICE|PRICES)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_33(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return False
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_34(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = None
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_35(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        None,
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_36(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        None,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_37(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        None,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_38(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_39(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_40(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_41(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"XX\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})XX"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_42(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([a-za-z][a-za-z'-]*(?:\s+[a-za-z][a-za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_43(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-ZA-Z][A-ZA-Z'-]*(?:\s+[A-ZA-Z][A-ZA-Z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_44(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        return False
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())


def x_is_doctor_specific_fee_request__mutmut_45(query: str, entities: Mapping[str, Any]) -> bool:
    if entities.get("doctor_name"):
        return True
    has_fee_question = bool(re.search(r"\b(fee|fees|cost|costs|price|prices|consultation)\b", query, re.IGNORECASE))
    if not has_fee_question:
        return False
    if re.search(r"\b(?:dr\.?|doctor|physician|specialist)\b", query, re.IGNORECASE):
        return True
    if re.search(r"\b(?:his|her|their)\b.{0,50}\b(?:fee|fees|cost|costs|price|prices)\b", query, re.IGNORECASE):
        return True
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if not named_fee:
        return True
    non_name_terms = {
        "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
        "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
        "available", "specialist", "profile", "clinic", "appointment", "her", "his",
        "their", "the", "is", "are", "for", "of", "how", "much",
    }
    return not any(word.lower() in non_name_terms for word in named_fee.group(1).split())

mutants_x_is_doctor_specific_fee_request__mutmut['_mutmut_orig'] = x_is_doctor_specific_fee_request__mutmut_orig # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_1'] = x_is_doctor_specific_fee_request__mutmut_1 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_2'] = x_is_doctor_specific_fee_request__mutmut_2 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_3'] = x_is_doctor_specific_fee_request__mutmut_3 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_4'] = x_is_doctor_specific_fee_request__mutmut_4 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_5'] = x_is_doctor_specific_fee_request__mutmut_5 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_6'] = x_is_doctor_specific_fee_request__mutmut_6 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_7'] = x_is_doctor_specific_fee_request__mutmut_7 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_8'] = x_is_doctor_specific_fee_request__mutmut_8 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_9'] = x_is_doctor_specific_fee_request__mutmut_9 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_10'] = x_is_doctor_specific_fee_request__mutmut_10 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_11'] = x_is_doctor_specific_fee_request__mutmut_11 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_12'] = x_is_doctor_specific_fee_request__mutmut_12 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_13'] = x_is_doctor_specific_fee_request__mutmut_13 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_14'] = x_is_doctor_specific_fee_request__mutmut_14 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_15'] = x_is_doctor_specific_fee_request__mutmut_15 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_16'] = x_is_doctor_specific_fee_request__mutmut_16 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_17'] = x_is_doctor_specific_fee_request__mutmut_17 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_18'] = x_is_doctor_specific_fee_request__mutmut_18 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_19'] = x_is_doctor_specific_fee_request__mutmut_19 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_20'] = x_is_doctor_specific_fee_request__mutmut_20 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_21'] = x_is_doctor_specific_fee_request__mutmut_21 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_22'] = x_is_doctor_specific_fee_request__mutmut_22 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_23'] = x_is_doctor_specific_fee_request__mutmut_23 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_24'] = x_is_doctor_specific_fee_request__mutmut_24 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_25'] = x_is_doctor_specific_fee_request__mutmut_25 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_26'] = x_is_doctor_specific_fee_request__mutmut_26 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_27'] = x_is_doctor_specific_fee_request__mutmut_27 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_28'] = x_is_doctor_specific_fee_request__mutmut_28 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_29'] = x_is_doctor_specific_fee_request__mutmut_29 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_30'] = x_is_doctor_specific_fee_request__mutmut_30 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_31'] = x_is_doctor_specific_fee_request__mutmut_31 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_32'] = x_is_doctor_specific_fee_request__mutmut_32 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_33'] = x_is_doctor_specific_fee_request__mutmut_33 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_34'] = x_is_doctor_specific_fee_request__mutmut_34 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_35'] = x_is_doctor_specific_fee_request__mutmut_35 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_36'] = x_is_doctor_specific_fee_request__mutmut_36 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_37'] = x_is_doctor_specific_fee_request__mutmut_37 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_38'] = x_is_doctor_specific_fee_request__mutmut_38 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_39'] = x_is_doctor_specific_fee_request__mutmut_39 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_40'] = x_is_doctor_specific_fee_request__mutmut_40 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_41'] = x_is_doctor_specific_fee_request__mutmut_41 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_42'] = x_is_doctor_specific_fee_request__mutmut_42 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_43'] = x_is_doctor_specific_fee_request__mutmut_43 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_44'] = x_is_doctor_specific_fee_request__mutmut_44 # type: ignore # mutmut generated
mutants_x_is_doctor_specific_fee_request__mutmut['x_is_doctor_specific_fee_request__mutmut_45'] = x_is_doctor_specific_fee_request__mutmut_45 # type: ignore # mutmut generated

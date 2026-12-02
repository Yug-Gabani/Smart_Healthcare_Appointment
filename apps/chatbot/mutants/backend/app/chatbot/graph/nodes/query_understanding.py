import re
import time
from typing import Dict, Any, List
from backend.app.chatbot.graph.state import ChatbotState
from backend.app.chatbot.rag.query_transform import rewrite_query_with_history

SPECIALTIES = ["cardiology", "cardiologist", "neurology", "neurologist", "pediatrics", "pediatrician", "dermatology", "dermatologist", "orthopedics", "orthopedic", "general medicine", "family medicine"]
MEDICINES = ["amoxicillin", "lisinopril", "metformin", "atorvastatin", "ibuprofen", "paracetamol", "acetaminophen", "albuterol", "omeprazole"]
DAYS_OF_WEEK = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
NON_NAME_TERMS = {
    "what", "who", "tell", "about", "doctor", "dr", "consultation", "consult",
    "cardiac", "cardiology", "service", "services", "fee", "fees", "cost", "price",
    "available", "specialist", "profile", "clinic", "appointment", "her", "his",
    "their", "the", "is", "are", "for", "of", "how", "much",
}
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__doctor_name_from_query__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__doctor_name_from_query__mutmut)
def _doctor_name_from_query(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_orig(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_1(query: str) -> str | None:
    
    explicit = None

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_2(query: str) -> str | None:
    
    explicit = re.search(
        None,
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_3(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        None,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_4(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        None,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_5(query: str) -> str | None:
    
    explicit = re.search(
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_6(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_7(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_8(query: str) -> str | None:
    
    explicit = re.search(
        r"XX\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))XX",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_9(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([a-za-z][a-za-z'-]*(?:\s+[a-za-z][a-za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_10(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:DR\.?|DOCTOR)\s+([A-ZA-Z][A-ZA-Z'-]*(?:\s+[A-ZA-Z][A-ZA-Z'-]*){0,2})(?=\s*(?:['’]S\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_11(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = None
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_12(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(None)
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_13(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(None).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_14(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(2).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_15(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip("XX .,'’XX")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_16(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = None
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_17(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.upper() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_18(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() not in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_19(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                return
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_20(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(None)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_21(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = None
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_22(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(None, "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_23(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", None, " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_24(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", None, flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_25(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=None)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_26(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub("", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_27(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_28(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_29(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), )
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_30(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"XX['’]s$XX", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_31(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]S$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_32(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "XXXX", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_33(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(None), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_34(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", "XX XX".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_35(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate or not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_36(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_37(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(None):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_38(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec not in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_39(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.upper() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_40(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = None
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_41(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        None,
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_42(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        None,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_43(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        None,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_44(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_45(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_46(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_47(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"XX\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})XX"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_48(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([a-za-z][a-za-z'-]*(?:\s+[a-za-z][a-za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_49(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-ZA-Z][A-ZA-Z'-]*(?:\s+[A-ZA-Z][A-ZA-Z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_50(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = None
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_51(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(None).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_52(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(2).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_53(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = None
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_54(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.upper().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_55(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) or not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_56(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_57(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(None) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_58(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word not in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_59(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and any(
            spec in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_60(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            None
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_61(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec not in candidate.lower() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None


def x__doctor_name_from_query__mutmut_62(query: str) -> str | None:
    
    explicit = re.search(
        r"\b(?:dr\.?|doctor)\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){0,2})(?=\s*(?:['’]s\b|[.,?!;:\]]|\s|$))",
        query,
        re.IGNORECASE,
    )

    if explicit:
        candidate = explicit.group(1).strip(" .,'’")
        name_words = []
        for word in candidate.split():
            if word.lower() in NON_NAME_TERMS:
                break
            name_words.append(word)
        candidate = re.sub(r"['’]s$", "", " ".join(name_words), flags=re.IGNORECASE)
        if candidate and not any(spec in candidate.lower() for spec in SPECIALTIES):
            return candidate.title()

    # Recognize a person-name-shaped fee query even without an honorific. This
    # prevents a misspelled/unknown doctor name from falling through to the
    # general services catalog and returning an unrelated service price.
    named_fee = re.search(
        r"\b([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})"
        r"(?:['’]s)?\s+(?:(?:consultation)\s+)?(?:fees?|costs?|prices?)\b",
        query,
        re.IGNORECASE,
    )
    if named_fee:
        candidate = named_fee.group(1).strip()
        words = candidate.lower().split()
        if not any(word in NON_NAME_TERMS for word in words) and not any(
            spec in candidate.upper() for spec in SPECIALTIES
        ):
            return candidate.title()

    return None

mutants_x__doctor_name_from_query__mutmut['_mutmut_orig'] = x__doctor_name_from_query__mutmut_orig # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_1'] = x__doctor_name_from_query__mutmut_1 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_2'] = x__doctor_name_from_query__mutmut_2 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_3'] = x__doctor_name_from_query__mutmut_3 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_4'] = x__doctor_name_from_query__mutmut_4 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_5'] = x__doctor_name_from_query__mutmut_5 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_6'] = x__doctor_name_from_query__mutmut_6 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_7'] = x__doctor_name_from_query__mutmut_7 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_8'] = x__doctor_name_from_query__mutmut_8 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_9'] = x__doctor_name_from_query__mutmut_9 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_10'] = x__doctor_name_from_query__mutmut_10 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_11'] = x__doctor_name_from_query__mutmut_11 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_12'] = x__doctor_name_from_query__mutmut_12 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_13'] = x__doctor_name_from_query__mutmut_13 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_14'] = x__doctor_name_from_query__mutmut_14 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_15'] = x__doctor_name_from_query__mutmut_15 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_16'] = x__doctor_name_from_query__mutmut_16 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_17'] = x__doctor_name_from_query__mutmut_17 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_18'] = x__doctor_name_from_query__mutmut_18 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_19'] = x__doctor_name_from_query__mutmut_19 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_20'] = x__doctor_name_from_query__mutmut_20 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_21'] = x__doctor_name_from_query__mutmut_21 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_22'] = x__doctor_name_from_query__mutmut_22 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_23'] = x__doctor_name_from_query__mutmut_23 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_24'] = x__doctor_name_from_query__mutmut_24 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_25'] = x__doctor_name_from_query__mutmut_25 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_26'] = x__doctor_name_from_query__mutmut_26 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_27'] = x__doctor_name_from_query__mutmut_27 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_28'] = x__doctor_name_from_query__mutmut_28 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_29'] = x__doctor_name_from_query__mutmut_29 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_30'] = x__doctor_name_from_query__mutmut_30 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_31'] = x__doctor_name_from_query__mutmut_31 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_32'] = x__doctor_name_from_query__mutmut_32 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_33'] = x__doctor_name_from_query__mutmut_33 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_34'] = x__doctor_name_from_query__mutmut_34 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_35'] = x__doctor_name_from_query__mutmut_35 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_36'] = x__doctor_name_from_query__mutmut_36 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_37'] = x__doctor_name_from_query__mutmut_37 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_38'] = x__doctor_name_from_query__mutmut_38 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_39'] = x__doctor_name_from_query__mutmut_39 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_40'] = x__doctor_name_from_query__mutmut_40 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_41'] = x__doctor_name_from_query__mutmut_41 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_42'] = x__doctor_name_from_query__mutmut_42 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_43'] = x__doctor_name_from_query__mutmut_43 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_44'] = x__doctor_name_from_query__mutmut_44 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_45'] = x__doctor_name_from_query__mutmut_45 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_46'] = x__doctor_name_from_query__mutmut_46 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_47'] = x__doctor_name_from_query__mutmut_47 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_48'] = x__doctor_name_from_query__mutmut_48 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_49'] = x__doctor_name_from_query__mutmut_49 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_50'] = x__doctor_name_from_query__mutmut_50 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_51'] = x__doctor_name_from_query__mutmut_51 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_52'] = x__doctor_name_from_query__mutmut_52 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_53'] = x__doctor_name_from_query__mutmut_53 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_54'] = x__doctor_name_from_query__mutmut_54 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_55'] = x__doctor_name_from_query__mutmut_55 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_56'] = x__doctor_name_from_query__mutmut_56 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_57'] = x__doctor_name_from_query__mutmut_57 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_58'] = x__doctor_name_from_query__mutmut_58 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_59'] = x__doctor_name_from_query__mutmut_59 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_60'] = x__doctor_name_from_query__mutmut_60 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_61'] = x__doctor_name_from_query__mutmut_61 # type: ignore # mutmut generated
mutants_x__doctor_name_from_query__mutmut['x__doctor_name_from_query__mutmut_62'] = x__doctor_name_from_query__mutmut_62 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__recent_doctor_context__mutmut)
def _recent_doctor_context(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_orig(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_1(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = None
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_2(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[+6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_3(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-7:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_4(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" or prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_5(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns or prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_6(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get(None) == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_7(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[+1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_8(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-2].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_9(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("XXroleXX") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_10(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("ROLE") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_11(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") != "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_12(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "XXuserXX" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_13(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "USER" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_14(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get(None, "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_15(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", None).strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_16(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_17(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", ).strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_18(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[+1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_19(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-2].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_20(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("XXcontentXX", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_21(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("CONTENT", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_22(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "XXXX").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_23(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() != current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_24(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = None
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_25(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:+1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_26(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-2]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_27(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = None
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_28(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(None)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_29(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = "XX XX".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_30(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get(None, "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_31(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", None) for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_32(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_33(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", ) for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_34(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("XXcontentXX", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_35(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("CONTENT", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_36(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "XXXX") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_37(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(None)


def x__recent_doctor_context__mutmut_38(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        None,
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_39(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        None,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_40(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        None,
    ))


def x__recent_doctor_context__mutmut_41(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_42(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_43(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        ))


def x__recent_doctor_context__mutmut_44(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"XX\b(?:dr\.?\s+[A-Za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|XX"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_45(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:dr\.?\s+[a-za-z]+|doctor directory|verified specialists|doctor:|physician profile)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))


def x__recent_doctor_context__mutmut_46(history: List[Dict[str, str]], current_query: str) -> bool:
    prior_turns = history[-6:]
    if prior_turns and prior_turns[-1].get("role") == "user" and prior_turns[-1].get("content", "").strip().casefold() == current_query.strip().casefold():
        prior_turns = prior_turns[:-1]
    context = " ".join(turn.get("content", "") for turn in prior_turns)
    return bool(re.search(
        r"\b(?:DR\.?\s+[A-ZA-Z]+|DOCTOR DIRECTORY|VERIFIED SPECIALISTS|DOCTOR:|PHYSICIAN PROFILE)\b|"
        r"\*\*[A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+\*\*\s*[—-]",
        context,
        re.IGNORECASE,
    ))

mutants_x__recent_doctor_context__mutmut['_mutmut_orig'] = x__recent_doctor_context__mutmut_orig # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_1'] = x__recent_doctor_context__mutmut_1 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_2'] = x__recent_doctor_context__mutmut_2 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_3'] = x__recent_doctor_context__mutmut_3 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_4'] = x__recent_doctor_context__mutmut_4 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_5'] = x__recent_doctor_context__mutmut_5 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_6'] = x__recent_doctor_context__mutmut_6 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_7'] = x__recent_doctor_context__mutmut_7 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_8'] = x__recent_doctor_context__mutmut_8 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_9'] = x__recent_doctor_context__mutmut_9 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_10'] = x__recent_doctor_context__mutmut_10 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_11'] = x__recent_doctor_context__mutmut_11 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_12'] = x__recent_doctor_context__mutmut_12 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_13'] = x__recent_doctor_context__mutmut_13 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_14'] = x__recent_doctor_context__mutmut_14 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_15'] = x__recent_doctor_context__mutmut_15 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_16'] = x__recent_doctor_context__mutmut_16 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_17'] = x__recent_doctor_context__mutmut_17 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_18'] = x__recent_doctor_context__mutmut_18 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_19'] = x__recent_doctor_context__mutmut_19 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_20'] = x__recent_doctor_context__mutmut_20 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_21'] = x__recent_doctor_context__mutmut_21 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_22'] = x__recent_doctor_context__mutmut_22 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_23'] = x__recent_doctor_context__mutmut_23 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_24'] = x__recent_doctor_context__mutmut_24 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_25'] = x__recent_doctor_context__mutmut_25 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_26'] = x__recent_doctor_context__mutmut_26 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_27'] = x__recent_doctor_context__mutmut_27 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_28'] = x__recent_doctor_context__mutmut_28 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_29'] = x__recent_doctor_context__mutmut_29 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_30'] = x__recent_doctor_context__mutmut_30 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_31'] = x__recent_doctor_context__mutmut_31 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_32'] = x__recent_doctor_context__mutmut_32 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_33'] = x__recent_doctor_context__mutmut_33 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_34'] = x__recent_doctor_context__mutmut_34 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_35'] = x__recent_doctor_context__mutmut_35 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_36'] = x__recent_doctor_context__mutmut_36 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_37'] = x__recent_doctor_context__mutmut_37 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_38'] = x__recent_doctor_context__mutmut_38 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_39'] = x__recent_doctor_context__mutmut_39 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_40'] = x__recent_doctor_context__mutmut_40 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_41'] = x__recent_doctor_context__mutmut_41 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_42'] = x__recent_doctor_context__mutmut_42 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_43'] = x__recent_doctor_context__mutmut_43 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_44'] = x__recent_doctor_context__mutmut_44 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_45'] = x__recent_doctor_context__mutmut_45 # type: ignore # mutmut generated
mutants_x__recent_doctor_context__mutmut['x__recent_doctor_context__mutmut_46'] = x__recent_doctor_context__mutmut_46 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut: MutantDict = {}  # type: ignore # mutmut generated




@_mutmut_mutated(mutants_x__doctor_name_from_history__mutmut)
def _doctor_name_from_history(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_orig(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_1(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(None):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_2(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = None

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_3(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get(None, "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_4(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", None)

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_5(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_6(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", )

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_7(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("XXcontentXX", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_8(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("CONTENT", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_9(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "XXXX")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_10(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = None
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_11(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            None,
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_12(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            None,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_13(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            None,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_14(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_15(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_16(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_17(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"XX\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})XX",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_18(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bdr\.?\s+([a-z][a-z'-]+(?:\s+[a-z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_19(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDR\.?\s+([A-Z][A-Z'-]+(?:\s+[A-Z][A-Z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_20(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get(None) != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_21(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("XXroleXX") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_22(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("ROLE") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_23(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") == "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_24(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "XXassistantXX":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_25(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "ASSISTANT":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_26(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            break

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_27(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = None
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_28(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            None,
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_29(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            None,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_30(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_31(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_32(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"XX\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*XX",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_33(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([a-z][a-za-z'-]+\s+[a-z][a-za-z'-]+(?:\s+[a-z][a-za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_34(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-ZA-Z'-]+\s+[A-Z][A-ZA-Z'-]+(?:\s+[A-Z][A-ZA-Z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_35(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(None).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_36(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(2).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_37(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = None
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_38(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            None,
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_39(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            None,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_40(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_41(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_42(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"XX(?:Physician Profile|Doctor)\s*:\s*XX"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_43(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:physician profile|doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_44(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:PHYSICIAN PROFILE|DOCTOR)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(1).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_45(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(None).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None




def x__doctor_name_from_history__mutmut_46(history: List[Dict[str, str]]) -> str | None:
    """Extract the full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference: Dr. Sarah Smith
        match = re.search(
            r"\bDr\.?\s+([A-Z][a-z'-]+(?:\s+[A-Z][a-z'-]+){0,2})",
            content,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).strip()

        if turn.get("role") != "assistant":
            continue

        # Bold doctor name: **Sarah Smith**
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+\s+[A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+)?)\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Plain-text profile: Physician Profile: Sarah Smith
        match = re.search(
            r"(?:Physician Profile|Doctor)\s*:\s*"
            r"([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){0,2})",
            content,
        )
        if match:
            return match.group(2).strip()

    return None

    """Extract a full doctor name from recent conversation history."""
    for turn in reversed(history):
        content = turn.get("content", "")

        # Explicit doctor reference, e.g. Dr. Sarah Smith
        match = re.search(
            r"\*\*([A-Z][A-Za-z'-]+(?:\s+[A-Z][A-Za-z'-]+){1,2})\*\*",
            content,
        )
        if match:
            return match.group(1).strip()

        # Doctor names displayed in assistant responses, e.g. **Sarah Smith**
        if turn.get("role") == "assistant":
            match = re.search(
                r"\*\*([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?)\*\*",
                content,
            )
            if match:
                return match.group(1).strip()

            # Plain-text profile names, e.g. "Physician Profile: Sarah Smith"
            match = re.search(
                r"(?:Physician Profile|Doctor)\s*:\s*"
                r"([A-Z][a-z]+(?:[-'][A-Za-z]+)?"
                r"(?:\s+[A-Z][a-z]+(?:[-'][A-Za-z]+)?){0,2})",
                content,
            )
            if match:
                return match.group(1).strip()

    return None

mutants_x__doctor_name_from_history__mutmut['_mutmut_orig'] = x__doctor_name_from_history__mutmut_orig # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_1'] = x__doctor_name_from_history__mutmut_1 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_2'] = x__doctor_name_from_history__mutmut_2 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_3'] = x__doctor_name_from_history__mutmut_3 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_4'] = x__doctor_name_from_history__mutmut_4 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_5'] = x__doctor_name_from_history__mutmut_5 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_6'] = x__doctor_name_from_history__mutmut_6 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_7'] = x__doctor_name_from_history__mutmut_7 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_8'] = x__doctor_name_from_history__mutmut_8 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_9'] = x__doctor_name_from_history__mutmut_9 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_10'] = x__doctor_name_from_history__mutmut_10 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_11'] = x__doctor_name_from_history__mutmut_11 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_12'] = x__doctor_name_from_history__mutmut_12 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_13'] = x__doctor_name_from_history__mutmut_13 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_14'] = x__doctor_name_from_history__mutmut_14 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_15'] = x__doctor_name_from_history__mutmut_15 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_16'] = x__doctor_name_from_history__mutmut_16 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_17'] = x__doctor_name_from_history__mutmut_17 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_18'] = x__doctor_name_from_history__mutmut_18 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_19'] = x__doctor_name_from_history__mutmut_19 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_20'] = x__doctor_name_from_history__mutmut_20 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_21'] = x__doctor_name_from_history__mutmut_21 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_22'] = x__doctor_name_from_history__mutmut_22 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_23'] = x__doctor_name_from_history__mutmut_23 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_24'] = x__doctor_name_from_history__mutmut_24 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_25'] = x__doctor_name_from_history__mutmut_25 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_26'] = x__doctor_name_from_history__mutmut_26 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_27'] = x__doctor_name_from_history__mutmut_27 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_28'] = x__doctor_name_from_history__mutmut_28 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_29'] = x__doctor_name_from_history__mutmut_29 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_30'] = x__doctor_name_from_history__mutmut_30 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_31'] = x__doctor_name_from_history__mutmut_31 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_32'] = x__doctor_name_from_history__mutmut_32 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_33'] = x__doctor_name_from_history__mutmut_33 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_34'] = x__doctor_name_from_history__mutmut_34 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_35'] = x__doctor_name_from_history__mutmut_35 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_36'] = x__doctor_name_from_history__mutmut_36 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_37'] = x__doctor_name_from_history__mutmut_37 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_38'] = x__doctor_name_from_history__mutmut_38 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_39'] = x__doctor_name_from_history__mutmut_39 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_40'] = x__doctor_name_from_history__mutmut_40 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_41'] = x__doctor_name_from_history__mutmut_41 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_42'] = x__doctor_name_from_history__mutmut_42 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_43'] = x__doctor_name_from_history__mutmut_43 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_44'] = x__doctor_name_from_history__mutmut_44 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_45'] = x__doctor_name_from_history__mutmut_45 # type: ignore # mutmut generated
mutants_x__doctor_name_from_history__mutmut['x__doctor_name_from_history__mutmut_46'] = x__doctor_name_from_history__mutmut_46 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_query_understanding_node__mutmut)
def query_understanding_node(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_orig(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_1(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = None
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_2(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = None
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_3(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") and state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_4(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get(None) or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_5(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("XXsanitized_queryXX") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_6(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("SANITIZED_QUERY") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_7(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get(None, "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_8(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", None)
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_9(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_10(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", )
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_11(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("XXuser_queryXX", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_12(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("USER_QUERY", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_13(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "XXXX")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_14(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = None

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_15(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get(None, [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_16(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", None)

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_17(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get([])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_18(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", )

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_19(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("XXhistoryXX", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_20(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("HISTORY", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_21(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = None

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_22(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(None, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_23(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, None)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_24(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_25(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, )

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_26(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = None
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_27(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = None

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_28(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.upper()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_29(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = None

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_30(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(None)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_31(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = None

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_32(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(None)

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_33(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        None,
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_34(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        None,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_35(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        None,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_36(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_37(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_38(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_39(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"XX\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\bXX",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_40(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:HE|SHE|HIS|HER|THEY|THEIR|HIM|THEM|UNKI|UNKE|UNKA|USKI|USKE|USKA)\b|\bAUR\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_41(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up or _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_42(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(None, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_43(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, None):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_44(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_45(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, ):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_46(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = None
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_47(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(None)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_48(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = None

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_49(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_50(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = None
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_51(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            None,
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_52(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            None,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_53(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_54(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_55(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"XX\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*XX",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_56(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([a-za-z][a-za-z'-]*(?:\s+[a-za-z][a-za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_57(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-ZA-Z][A-ZA-Z'-]*(?:\s+[A-ZA-Z][A-ZA-Z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_58(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name or _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_59(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(None, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_60(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, None):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_61(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_62(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, ):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_63(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = None
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_64(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(None).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_65(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(2).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_66(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_67(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(None):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_68(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.upper() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_69(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() not in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_70(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = None

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_71(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = None


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_72(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["XXdoctor_nameXX"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_73(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["DOCTOR_NAME"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_74(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec not in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_75(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med not in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_76(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = None
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_77(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["XXmedicine_nameXX"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_78(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["MEDICINE_NAME"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_79(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            return

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_80(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day not in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_81(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = None
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_82(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(None, standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_83(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", None)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_84(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_85(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", )
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_86(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"XX\b\d{4}-\d{2}-\d{2}\bXX", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_87(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "XXstandalone_queryXX": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_88(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "STANDALONE_QUERY": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_89(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "XXextracted_entitiesXX": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_90(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "EXTRACTED_ENTITIES": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_91(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_92(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_93(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get(None, {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_94(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", None), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_95(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get({}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_96(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", ), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_97(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_98(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "query_understanding": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_99(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "XXquery_understandingXX": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_100(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "QUERY_UNDERSTANDING": (time.time() - start_time) * 1000},
    }


def x_query_understanding_node__mutmut_101(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) / 1000},
    }


def x_query_understanding_node__mutmut_102(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() + start_time) * 1000},
    }


def x_query_understanding_node__mutmut_103(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 3: Query Understanding
    - Resolves conversational follow-ups and pronouns using sliding history.
    - Extracts structured domain entities (doctor, specialty, medicine, date).
    - Produces a standalone, disambiguated query.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    history = state.get("history", [])

    # 1. Rewrite query with conversational history
    standalone = rewrite_query_with_history(query, history)

    # 2. Extract clinical domain entities
    entities: Dict[str, Any] = {}
    q_lower = standalone.lower()

    # Doctor Name Extraction: First check generic pattern (Dr. <Name> or Doctor <Name>)
    
    
    # Doctor Name Extraction
    doctor_name = _doctor_name_from_query(standalone)

    # Resolve pronoun-based follow-ups using the full name in conversation history.
    is_doctor_follow_up = bool(re.search(
        r"\b(?:he|she|his|her|they|their|him|them|unki|unke|unka|uski|uske|uska)\b|\baur\b",
        query,
        re.IGNORECASE,
    ))

    if is_doctor_follow_up and _recent_doctor_context(history, query):
        history_doctor = _doctor_name_from_history(history)
        if history_doctor:
            doctor_name = history_doctor

    # Recognize a bare doctor name only in an existing doctor conversation.
    if not doctor_name:
        bare_name = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*){1,2})\s*[?.!]*\s*",
            query,
        )
        if bare_name and _recent_doctor_context(history, query):
            candidate = bare_name.group(1).strip()
            if not any(word.lower() in NON_NAME_TERMS for word in candidate.split()):
                doctor_name = candidate.title()

    if doctor_name:
        entities["doctor_name"] = doctor_name


    # Specialty Extraction
    for spec in SPECIALTIES:
        if spec in q_lower:
            # Map agent names to clinical specialty
            if "cardio" in spec:
                entities["specialty"] = "Cardiology"
            elif "neuro" in spec:
                entities["specialty"] = "Neurology"
            elif "pediatric" in spec:
                entities["specialty"] = "Pediatrics"
            elif "dermat" in spec:
                entities["specialty"] = "Dermatology"
            elif "ortho" in spec:
                entities["specialty"] = "Orthopedics"
            else:
                entities["specialty"] = "General Medicine"
            break

    # Medicine Extraction
    for med in MEDICINES:
        if med in q_lower:
            entities["medicine_name"] = med.title()
            break

    # Day of week
    for day in DAYS_OF_WEEK:
        if day in q_lower:
            entities["day_of_week"] = day.title()
            break

    # Date pattern (YYYY-MM-DD)
    date_match = re.search(r"\b\d{4}-\d{2}-\d{2}\b", standalone)
    if date_match:
        entities["date"] = date_match.group(0)

    return {
        "standalone_query": standalone,
        "extracted_entities": entities,
        "latency_records": {**state.get("latency_records", {}), "query_understanding": (time.time() - start_time) * 1001},
    }

mutants_x_query_understanding_node__mutmut['_mutmut_orig'] = x_query_understanding_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_1'] = x_query_understanding_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_2'] = x_query_understanding_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_3'] = x_query_understanding_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_4'] = x_query_understanding_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_5'] = x_query_understanding_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_6'] = x_query_understanding_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_7'] = x_query_understanding_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_8'] = x_query_understanding_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_9'] = x_query_understanding_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_10'] = x_query_understanding_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_11'] = x_query_understanding_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_12'] = x_query_understanding_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_13'] = x_query_understanding_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_14'] = x_query_understanding_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_15'] = x_query_understanding_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_16'] = x_query_understanding_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_17'] = x_query_understanding_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_18'] = x_query_understanding_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_19'] = x_query_understanding_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_20'] = x_query_understanding_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_21'] = x_query_understanding_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_22'] = x_query_understanding_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_23'] = x_query_understanding_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_24'] = x_query_understanding_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_25'] = x_query_understanding_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_26'] = x_query_understanding_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_27'] = x_query_understanding_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_28'] = x_query_understanding_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_29'] = x_query_understanding_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_30'] = x_query_understanding_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_31'] = x_query_understanding_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_32'] = x_query_understanding_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_33'] = x_query_understanding_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_34'] = x_query_understanding_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_35'] = x_query_understanding_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_36'] = x_query_understanding_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_37'] = x_query_understanding_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_38'] = x_query_understanding_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_39'] = x_query_understanding_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_40'] = x_query_understanding_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_41'] = x_query_understanding_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_42'] = x_query_understanding_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_43'] = x_query_understanding_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_44'] = x_query_understanding_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_45'] = x_query_understanding_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_46'] = x_query_understanding_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_47'] = x_query_understanding_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_48'] = x_query_understanding_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_49'] = x_query_understanding_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_50'] = x_query_understanding_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_51'] = x_query_understanding_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_52'] = x_query_understanding_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_53'] = x_query_understanding_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_54'] = x_query_understanding_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_55'] = x_query_understanding_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_56'] = x_query_understanding_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_57'] = x_query_understanding_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_58'] = x_query_understanding_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_59'] = x_query_understanding_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_60'] = x_query_understanding_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_61'] = x_query_understanding_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_62'] = x_query_understanding_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_63'] = x_query_understanding_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_64'] = x_query_understanding_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_65'] = x_query_understanding_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_66'] = x_query_understanding_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_67'] = x_query_understanding_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_68'] = x_query_understanding_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_69'] = x_query_understanding_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_70'] = x_query_understanding_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_71'] = x_query_understanding_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_72'] = x_query_understanding_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_73'] = x_query_understanding_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_74'] = x_query_understanding_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_75'] = x_query_understanding_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_76'] = x_query_understanding_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_77'] = x_query_understanding_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_78'] = x_query_understanding_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_79'] = x_query_understanding_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_80'] = x_query_understanding_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_81'] = x_query_understanding_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_82'] = x_query_understanding_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_83'] = x_query_understanding_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_84'] = x_query_understanding_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_85'] = x_query_understanding_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_86'] = x_query_understanding_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_87'] = x_query_understanding_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_88'] = x_query_understanding_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_89'] = x_query_understanding_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_90'] = x_query_understanding_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_91'] = x_query_understanding_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_92'] = x_query_understanding_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_93'] = x_query_understanding_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_94'] = x_query_understanding_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_95'] = x_query_understanding_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_96'] = x_query_understanding_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_97'] = x_query_understanding_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_98'] = x_query_understanding_node__mutmut_98 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_99'] = x_query_understanding_node__mutmut_99 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_100'] = x_query_understanding_node__mutmut_100 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_101'] = x_query_understanding_node__mutmut_101 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_102'] = x_query_understanding_node__mutmut_102 # type: ignore # mutmut generated
mutants_x_query_understanding_node__mutmut['x_query_understanding_node__mutmut_103'] = x_query_understanding_node__mutmut_103 # type: ignore # mutmut generated

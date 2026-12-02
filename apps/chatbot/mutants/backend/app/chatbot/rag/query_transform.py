import re
from typing import List, Optional
from backend.app.core.config import settings
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_rewrite_query_with_history__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_rewrite_query_with_history__mutmut)
def rewrite_query_with_history(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_orig(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_1(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_2(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = None
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_3(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[+4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_4(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-5:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_5(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = None

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_6(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join(None)

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_7(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = "XX XX".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_8(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get(None, "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_9(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", None) for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_10(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_11(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", ) for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_12(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("XXcontentXX", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_13(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("CONTENT", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_14(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "XXXX") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_15(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = None
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_16(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = None
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_17(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(None)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_18(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue not in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_19(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.upper()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_20(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = None
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_21(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            None,
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_22(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            None,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_23(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            None,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_24(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_25(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_26(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_27(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"XX\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])XX",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_28(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(dr\.?\s+[a-za-z]+(?:\s+[a-za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_29(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(DR\.?\s+[A-ZA-Z]+(?:\s+[A-ZA-Z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_30(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_31(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = None
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_32(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(None, context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_33(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", None)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_34(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_35(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", )
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_36(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"XX\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]XX", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_37(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([a-z][a-za-z]+\s+[a-z][a-za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_38(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-ZA-Z]+\s+[A-Z][A-ZA-Z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_39(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = None
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_40(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(None, context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_41(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", None, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_42(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, None)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_43(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_44(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_45(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, )
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_46(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"XX\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\bXX", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_47(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(amoxicillin|lisinopril|metformin|atorvastatin|ibuprofen|paracetamol|albuterol|omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_48(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(AMOXICILLIN|LISINOPRIL|METFORMIN|ATORVASTATIN|IBUPROFEN|PARACETAMOL|ALBUTEROL|OMEPRAZOLE)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_49(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = None
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_50(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(None, context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_51(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", None, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_52(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, None)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_53(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_54(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_55(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, )
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_56(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"XX\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\bXX", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_57(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(cardiology|neurology|pediatrics|dermatology|orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_58(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(CARDIOLOGY|NEUROLOGY|PEDIATRICS|DERMATOLOGY|ORTHOPEDICS)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_59(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = None
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_60(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match or any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_61(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(None):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_62(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p not in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_63(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.upper() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_64(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = None
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_65(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(None).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_66(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(2).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_67(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_68(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(None, doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_69(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", None, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_70(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, None):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_71(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_72(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_73(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, ):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_74(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"XXdr\.?\sXX", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_75(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"DR\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_76(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = None
            rewritten = f"{query} [regarding {doctor_reference}]"
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()


def x_rewrite_query_with_history__mutmut_77(query: str, history: List[dict]) -> str:
    """
    Resolve coreferences, pronouns (e.g. 'he', 'she', 'that doctor', 'this medicine')
    and conversational context to produce a standalone query.
    """
    if not history:
        return query.strip()

    # Get the last 2-3 assistant and user messages
    recent_turns = history[-4:]
    context_text = " ".join([t.get("content", "") for t in recent_turns])

    # Check for pronoun or contextual follow-up indicators
    follow_up_cues = [
        " he ", " she ", " his ", " her ", " they ", " that ", " this ", " it ", " their ",
        " aur ", " unki ", " uski ", " unka ", " uska ", " iski ", " iska ", " woh ", " ye ",
    ]
    has_cue = any(cue in f" {query.lower()} " for cue in follow_up_cues)
    
    # Extract entities from recent context if follow-up detected
    if has_cue:
        # Check if recent context mentioned a doctor
        doc_match = re.search(
            r"\b(Dr\.?\s+[A-Za-z]+(?:\s+[A-Za-z]+){0,2})(?=\b|['’.,;:!?])",
            context_text,
            re.IGNORECASE,
        )
        if not doc_match:
            # Previous verified directory responses render the doctor's name in bold.
            doc_match = re.search(r"\*\*([A-Z][A-Za-z]+\s+[A-Z][A-Za-z]+)\*\*\s*[—-]", context_text)
        med_match = re.search(r"\b(Amoxicillin|Lisinopril|Metformin|Atorvastatin|Ibuprofen|Paracetamol|Albuterol|Omeprazole)\b", context_text, re.IGNORECASE)
        spec_match = re.search(r"\b(Cardiology|Neurology|Pediatrics|Dermatology|Orthopedics)\b", context_text, re.IGNORECASE)
        
        rewritten = query
        if doc_match and any(p in query.lower() for p in [
            "he", "she", "his", "her", "that doctor", "unki", "uski", "unka", "uska", "aur",
        ]):
            doctor_reference = doc_match.group(1).strip()
            if not re.match(r"dr\.?\s", doctor_reference, re.IGNORECASE):
                doctor_reference = f"Dr. {doctor_reference}"
            rewritten = None
        elif med_match and any(p in query.lower() for p in ["it", "this medicine", "that drug", "dosage"]):
            rewritten = f"{query} [regarding {med_match.group(1)}]"
        elif spec_match and any(p in query.lower() for p in ["they", "there", "department"]):
            rewritten = f"{query} [department: {spec_match.group(1)}]"
            
        return rewritten.strip()

    return query.strip()

mutants_x_rewrite_query_with_history__mutmut['_mutmut_orig'] = x_rewrite_query_with_history__mutmut_orig # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_1'] = x_rewrite_query_with_history__mutmut_1 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_2'] = x_rewrite_query_with_history__mutmut_2 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_3'] = x_rewrite_query_with_history__mutmut_3 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_4'] = x_rewrite_query_with_history__mutmut_4 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_5'] = x_rewrite_query_with_history__mutmut_5 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_6'] = x_rewrite_query_with_history__mutmut_6 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_7'] = x_rewrite_query_with_history__mutmut_7 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_8'] = x_rewrite_query_with_history__mutmut_8 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_9'] = x_rewrite_query_with_history__mutmut_9 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_10'] = x_rewrite_query_with_history__mutmut_10 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_11'] = x_rewrite_query_with_history__mutmut_11 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_12'] = x_rewrite_query_with_history__mutmut_12 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_13'] = x_rewrite_query_with_history__mutmut_13 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_14'] = x_rewrite_query_with_history__mutmut_14 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_15'] = x_rewrite_query_with_history__mutmut_15 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_16'] = x_rewrite_query_with_history__mutmut_16 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_17'] = x_rewrite_query_with_history__mutmut_17 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_18'] = x_rewrite_query_with_history__mutmut_18 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_19'] = x_rewrite_query_with_history__mutmut_19 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_20'] = x_rewrite_query_with_history__mutmut_20 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_21'] = x_rewrite_query_with_history__mutmut_21 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_22'] = x_rewrite_query_with_history__mutmut_22 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_23'] = x_rewrite_query_with_history__mutmut_23 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_24'] = x_rewrite_query_with_history__mutmut_24 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_25'] = x_rewrite_query_with_history__mutmut_25 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_26'] = x_rewrite_query_with_history__mutmut_26 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_27'] = x_rewrite_query_with_history__mutmut_27 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_28'] = x_rewrite_query_with_history__mutmut_28 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_29'] = x_rewrite_query_with_history__mutmut_29 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_30'] = x_rewrite_query_with_history__mutmut_30 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_31'] = x_rewrite_query_with_history__mutmut_31 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_32'] = x_rewrite_query_with_history__mutmut_32 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_33'] = x_rewrite_query_with_history__mutmut_33 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_34'] = x_rewrite_query_with_history__mutmut_34 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_35'] = x_rewrite_query_with_history__mutmut_35 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_36'] = x_rewrite_query_with_history__mutmut_36 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_37'] = x_rewrite_query_with_history__mutmut_37 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_38'] = x_rewrite_query_with_history__mutmut_38 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_39'] = x_rewrite_query_with_history__mutmut_39 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_40'] = x_rewrite_query_with_history__mutmut_40 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_41'] = x_rewrite_query_with_history__mutmut_41 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_42'] = x_rewrite_query_with_history__mutmut_42 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_43'] = x_rewrite_query_with_history__mutmut_43 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_44'] = x_rewrite_query_with_history__mutmut_44 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_45'] = x_rewrite_query_with_history__mutmut_45 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_46'] = x_rewrite_query_with_history__mutmut_46 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_47'] = x_rewrite_query_with_history__mutmut_47 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_48'] = x_rewrite_query_with_history__mutmut_48 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_49'] = x_rewrite_query_with_history__mutmut_49 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_50'] = x_rewrite_query_with_history__mutmut_50 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_51'] = x_rewrite_query_with_history__mutmut_51 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_52'] = x_rewrite_query_with_history__mutmut_52 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_53'] = x_rewrite_query_with_history__mutmut_53 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_54'] = x_rewrite_query_with_history__mutmut_54 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_55'] = x_rewrite_query_with_history__mutmut_55 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_56'] = x_rewrite_query_with_history__mutmut_56 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_57'] = x_rewrite_query_with_history__mutmut_57 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_58'] = x_rewrite_query_with_history__mutmut_58 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_59'] = x_rewrite_query_with_history__mutmut_59 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_60'] = x_rewrite_query_with_history__mutmut_60 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_61'] = x_rewrite_query_with_history__mutmut_61 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_62'] = x_rewrite_query_with_history__mutmut_62 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_63'] = x_rewrite_query_with_history__mutmut_63 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_64'] = x_rewrite_query_with_history__mutmut_64 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_65'] = x_rewrite_query_with_history__mutmut_65 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_66'] = x_rewrite_query_with_history__mutmut_66 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_67'] = x_rewrite_query_with_history__mutmut_67 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_68'] = x_rewrite_query_with_history__mutmut_68 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_69'] = x_rewrite_query_with_history__mutmut_69 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_70'] = x_rewrite_query_with_history__mutmut_70 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_71'] = x_rewrite_query_with_history__mutmut_71 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_72'] = x_rewrite_query_with_history__mutmut_72 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_73'] = x_rewrite_query_with_history__mutmut_73 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_74'] = x_rewrite_query_with_history__mutmut_74 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_75'] = x_rewrite_query_with_history__mutmut_75 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_76'] = x_rewrite_query_with_history__mutmut_76 # type: ignore # mutmut generated
mutants_x_rewrite_query_with_history__mutmut['x_rewrite_query_with_history__mutmut_77'] = x_rewrite_query_with_history__mutmut_77 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_expand_queries__mutmut)
def expand_queries(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_orig(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_1(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = None
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_2(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = None
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_3(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.upper()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_4(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower and "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_5(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower and "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_6(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "XXbookXX" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_7(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "BOOK" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_8(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" not in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_9(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "XXscheduleXX" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_10(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "SCHEDULE" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_11(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" not in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_12(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "XXappointmentXX" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_13(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "APPOINTMENT" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_14(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" not in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_15(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(None)
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_16(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower and "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_17(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "XXdoctorXX" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_18(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "DOCTOR" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_19(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" not in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_20(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "XXspecialistXX" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_21(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "SPECIALIST" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_22(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" not in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_23(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower and "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_24(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower and "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_25(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "XXcostXX" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_26(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "COST" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_27(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" not in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_28(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "XXfeeXX" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_29(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "FEE" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_30(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" not in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_31(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "XXpriceXX" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_32(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "PRICE" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_33(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" not in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_34(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower and "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_35(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "XXcancelXX" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_36(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "CANCEL" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_37(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" not in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_38(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "XXrescheduleXX" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_39(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "RESCHEDULE" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_40(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" not in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_41(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(None)
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_42(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower and "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_43(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "XXinsuranceXX" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_44(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "INSURANCE" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_45(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" not in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_46(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "XXcoverageXX" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_47(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "COVERAGE" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_48(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" not in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_49(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(None)
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_50(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower and "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_51(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "XXtriageXX" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_52(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "TRIAGE" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_53(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" not in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_54(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "XXsymptomXX" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_55(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "SYMPTOM" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_56(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" not in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(queries))  # Deduplicate preserving order


def x_expand_queries__mutmut_57(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(None)  # Deduplicate preserving order


def x_expand_queries__mutmut_58(query: str) -> List[str]:
    """
    Generate query expansions and synonyms to improve retrieval recall.
    """
    queries = [query]
    q_lower = query.lower()
    
    # Domain expansions
    if "book" in q_lower or "schedule" in q_lower or "appointment" in q_lower:
        queries.append(f"how to book appointment in PulseCare portal {query}")
    if "doctor" in q_lower or "specialist" in q_lower:
        queries.append(f"PulseCare doctor directory available specialties {query}")
    if "cost" in q_lower or "fee" in q_lower or "price" in q_lower:
        queries.append(f"consultation fee medical services pricing {query}")
    if "cancel" in q_lower or "reschedule" in q_lower:
        queries.append(f"cancellation policy refund 24 hours notice {query}")
    if "insurance" in q_lower or "coverage" in q_lower:
        queries.append(f"insurance plans accepted Blue Cross Medicare {query}")
    if "triage" in q_lower or "symptom" in q_lower:
        queries.append(f"PulseCare AI clinical triage severity assessment {query}")

    return list(dict.fromkeys(None))  # Deduplicate preserving order

mutants_x_expand_queries__mutmut['_mutmut_orig'] = x_expand_queries__mutmut_orig # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_1'] = x_expand_queries__mutmut_1 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_2'] = x_expand_queries__mutmut_2 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_3'] = x_expand_queries__mutmut_3 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_4'] = x_expand_queries__mutmut_4 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_5'] = x_expand_queries__mutmut_5 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_6'] = x_expand_queries__mutmut_6 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_7'] = x_expand_queries__mutmut_7 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_8'] = x_expand_queries__mutmut_8 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_9'] = x_expand_queries__mutmut_9 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_10'] = x_expand_queries__mutmut_10 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_11'] = x_expand_queries__mutmut_11 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_12'] = x_expand_queries__mutmut_12 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_13'] = x_expand_queries__mutmut_13 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_14'] = x_expand_queries__mutmut_14 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_15'] = x_expand_queries__mutmut_15 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_16'] = x_expand_queries__mutmut_16 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_17'] = x_expand_queries__mutmut_17 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_18'] = x_expand_queries__mutmut_18 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_19'] = x_expand_queries__mutmut_19 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_20'] = x_expand_queries__mutmut_20 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_21'] = x_expand_queries__mutmut_21 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_22'] = x_expand_queries__mutmut_22 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_23'] = x_expand_queries__mutmut_23 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_24'] = x_expand_queries__mutmut_24 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_25'] = x_expand_queries__mutmut_25 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_26'] = x_expand_queries__mutmut_26 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_27'] = x_expand_queries__mutmut_27 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_28'] = x_expand_queries__mutmut_28 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_29'] = x_expand_queries__mutmut_29 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_30'] = x_expand_queries__mutmut_30 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_31'] = x_expand_queries__mutmut_31 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_32'] = x_expand_queries__mutmut_32 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_33'] = x_expand_queries__mutmut_33 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_34'] = x_expand_queries__mutmut_34 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_35'] = x_expand_queries__mutmut_35 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_36'] = x_expand_queries__mutmut_36 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_37'] = x_expand_queries__mutmut_37 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_38'] = x_expand_queries__mutmut_38 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_39'] = x_expand_queries__mutmut_39 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_40'] = x_expand_queries__mutmut_40 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_41'] = x_expand_queries__mutmut_41 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_42'] = x_expand_queries__mutmut_42 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_43'] = x_expand_queries__mutmut_43 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_44'] = x_expand_queries__mutmut_44 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_45'] = x_expand_queries__mutmut_45 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_46'] = x_expand_queries__mutmut_46 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_47'] = x_expand_queries__mutmut_47 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_48'] = x_expand_queries__mutmut_48 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_49'] = x_expand_queries__mutmut_49 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_50'] = x_expand_queries__mutmut_50 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_51'] = x_expand_queries__mutmut_51 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_52'] = x_expand_queries__mutmut_52 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_53'] = x_expand_queries__mutmut_53 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_54'] = x_expand_queries__mutmut_54 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_55'] = x_expand_queries__mutmut_55 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_56'] = x_expand_queries__mutmut_56 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_57'] = x_expand_queries__mutmut_57 # type: ignore # mutmut generated
mutants_x_expand_queries__mutmut['x_expand_queries__mutmut_58'] = x_expand_queries__mutmut_58 # type: ignore # mutmut generated

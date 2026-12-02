import time
from typing import Dict, Any, Optional
import urllib.request
import json
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.app.core.config import settings
from backend.app.models.medicine import Medicine

# In-memory TTL cache for external medicine lookups
_medicine_cache: Dict[str, Dict[str, Any]] = {}
CACHE_TTL_SECONDS = 3600  # 1 hour
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_lookup_medicine__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_lookup_medicine__mutmut)
async def lookup_medicine(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_orig(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_1(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = None
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_2(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = None
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_3(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        None
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_4(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            None
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_5(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(None).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_6(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) & (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_7(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(None)) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_8(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(None))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_9(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = None
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_10(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "XXstatusXX": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_11(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "STATUS": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_12(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "XXfound_internalXX",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_13(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "FOUND_INTERNAL",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_14(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "XXsourceXX": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_15(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "SOURCE": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_16(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "XXPulseCare Pharmacy FormularyXX",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_17(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "pulsecare pharmacy formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_18(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PULSECARE PHARMACY FORMULARY",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_19(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "XXmedicine_nameXX": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_20(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "MEDICINE_NAME": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_21(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "XXgeneric_nameXX": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_22(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "GENERIC_NAME": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_23(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "XXdosage_formXX": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_24(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "DOSAGE_FORM": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_25(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "XXstandard_dosageXX": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_26(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "STANDARD_DOSAGE": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_27(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "XXindicationsXX": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_28(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "INDICATIONS": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_29(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "XXcontraindicationsXX": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_30(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "CONTRAINDICATIONS": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_31(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "XXcommon_side_effectsXX": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_32(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "COMMON_SIDE_EFFECTS": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_33(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "XXrequires_prescriptionXX": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_34(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "REQUIRES_PRESCRIPTION": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_35(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "XXestimated_priceXX": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_36(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "ESTIMATED_PRICE": f"${med.price:.2f}",
            "disclaimer": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_37(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "XXdisclaimerXX": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_38(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "DISCLAIMER": "Informational only. Do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_39(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "XXInformational only. Do not change or initiate dosages without physician instruction.XX",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_40(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "informational only. do not change or initiate dosages without physician instruction.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }


async def x_lookup_medicine__mutmut_41(
    db: AsyncSession,
    name: str,
) -> Dict[str, Any]:
    """
    Look up clinical medication information:
    1. Primary: Internal PulseCare Medicine Catalog
    2. Secondary: Cached external OpenFDA API lookup
    """
    clean_name = name.strip()
    
    # 1. Search internal database
    result = await db.execute(
        select(Medicine).where(
            (Medicine.name.ilike(f"%{clean_name}%")) | 
            (Medicine.generic_name.ilike(f"%{clean_name}%"))
        )
    )
    med = result.scalars().first()
    
    if med:
        return {
            "status": "found_internal",
            "source": "PulseCare Pharmacy Formulary",
            "medicine_name": med.name,
            "generic_name": med.generic_name,
            "dosage_form": med.dosage_form,
            "standard_dosage": med.standard_dosage,
            "indications": med.indications,
            "contraindications": med.contraindications,
            "common_side_effects": med.side_effects,
            "requires_prescription": med.requires_prescription,
            "estimated_price": f"${med.price:.2f}",
            "disclaimer": "INFORMATIONAL ONLY. DO NOT CHANGE OR INITIATE DOSAGES WITHOUT PHYSICIAN INSTRUCTION.",
        }

    # 2. Check external cache
    cache_key = clean_name.lower()
    now = time.time()
    if cache_key in _medicine_cache:
        entry = _medicine_cache[cache_key]
        if now - entry["timestamp"] < CACHE_TTL_SECONDS:
            return entry["data"]

    # 3. Fallback: Query openFDA Drug Labeling API if enabled
    if settings.FEATURE_EXTERNAL_MEDICINE_API:
        try:
            url = f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{urllib.parse.quote(clean_name)}+openfda.brand_name:{urllib.parse.quote(clean_name)}&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "PulseCareHealthcareBot/1.0"})
            with urllib.request.urlopen(req, timeout=3.0) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    results = data.get("results", [])
                    if results:
                        item = results[0]
                        fda_indications = item.get("indications_and_usage", ["Consult medication guide."])[0][:300]
                        fda_warnings = item.get("warnings", ["Consult healthcare provider."])[0][:300]
                        fda_adverse = item.get("adverse_reactions", ["Consult package insert."])[0][:300]
                        
                        out = {
                            "status": "found_external",
                            "source": "US FDA Drug Information Directory",
                            "medicine_name": clean_name.title(),
                            "generic_name": clean_name.title(),
                            "indications": fda_indications,
                            "warnings": fda_warnings,
                            "common_side_effects": fda_adverse,
                            "disclaimer": "Retrieved from FDA open database. Always consult a PulseCare clinician or pharmacist.",
                        }
                        _medicine_cache[cache_key] = {"data": out, "timestamp": now}
                        return out
        except Exception:
            pass  # Fall through to not_found

    return {
        "status": "not_found",
        "message": f"Medicine '{clean_name}' was not found in the PulseCare formulary or verified databases. Please verify spelling or consult a PulseCare doctor or pharmacist.",
    }

mutants_x_lookup_medicine__mutmut['_mutmut_orig'] = x_lookup_medicine__mutmut_orig # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_1'] = x_lookup_medicine__mutmut_1 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_2'] = x_lookup_medicine__mutmut_2 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_3'] = x_lookup_medicine__mutmut_3 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_4'] = x_lookup_medicine__mutmut_4 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_5'] = x_lookup_medicine__mutmut_5 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_6'] = x_lookup_medicine__mutmut_6 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_7'] = x_lookup_medicine__mutmut_7 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_8'] = x_lookup_medicine__mutmut_8 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_9'] = x_lookup_medicine__mutmut_9 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_10'] = x_lookup_medicine__mutmut_10 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_11'] = x_lookup_medicine__mutmut_11 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_12'] = x_lookup_medicine__mutmut_12 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_13'] = x_lookup_medicine__mutmut_13 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_14'] = x_lookup_medicine__mutmut_14 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_15'] = x_lookup_medicine__mutmut_15 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_16'] = x_lookup_medicine__mutmut_16 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_17'] = x_lookup_medicine__mutmut_17 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_18'] = x_lookup_medicine__mutmut_18 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_19'] = x_lookup_medicine__mutmut_19 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_20'] = x_lookup_medicine__mutmut_20 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_21'] = x_lookup_medicine__mutmut_21 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_22'] = x_lookup_medicine__mutmut_22 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_23'] = x_lookup_medicine__mutmut_23 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_24'] = x_lookup_medicine__mutmut_24 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_25'] = x_lookup_medicine__mutmut_25 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_26'] = x_lookup_medicine__mutmut_26 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_27'] = x_lookup_medicine__mutmut_27 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_28'] = x_lookup_medicine__mutmut_28 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_29'] = x_lookup_medicine__mutmut_29 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_30'] = x_lookup_medicine__mutmut_30 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_31'] = x_lookup_medicine__mutmut_31 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_32'] = x_lookup_medicine__mutmut_32 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_33'] = x_lookup_medicine__mutmut_33 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_34'] = x_lookup_medicine__mutmut_34 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_35'] = x_lookup_medicine__mutmut_35 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_36'] = x_lookup_medicine__mutmut_36 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_37'] = x_lookup_medicine__mutmut_37 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_38'] = x_lookup_medicine__mutmut_38 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_39'] = x_lookup_medicine__mutmut_39 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_40'] = x_lookup_medicine__mutmut_40 # type: ignore # mutmut generated
mutants_x_lookup_medicine__mutmut['x_lookup_medicine__mutmut_41'] = x_lookup_medicine__mutmut_41 # type: ignore # mutmut generated

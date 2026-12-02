from typing import Dict, Any, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from backend.app.models.doctor import Doctor
from backend.app.models.appointment import Appointment, AppointmentStatus
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_search_doctors__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_search_doctors__mutmut)
async def search_doctors(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_orig(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_1(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = None
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_2(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(None)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_3(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(None).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_4(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(None).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_5(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(None)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_6(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available != True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_7(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == False)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_8(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = None
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_9(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(None)
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_10(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(None))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_11(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = None
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_12(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(None)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_13(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = None
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_14(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = ""
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_15(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = None

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_16(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(None, "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_17(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", None, name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_18(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", None, flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_19(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=None).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_20(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub("", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_21(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_22(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_23(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), ).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_24(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"XX^(?:dr\.?|doctor)\s+XX", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_25(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:DR\.?|DOCTOR)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_26(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "XXXX", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_27(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = None
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_28(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = None
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_29(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if (d.user) and False else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_30(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if (d.user) or True else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_31(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "XXUnknown DoctorXX"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_32(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "unknown doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_33(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "UNKNOWN DOCTOR"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_34(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name or clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_35(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.upper() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_36(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_37(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.upper():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_38(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            break
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_39(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append(None)
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_40(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "XXdoctor_idXX": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_41(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "DOCTOR_ID": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_42(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "XXnameXX": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_43(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "NAME": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_44(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "XXspecialtyXX": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_45(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "SPECIALTY": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_46(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "XXqualificationsXX": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_47(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "QUALIFICATIONS": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_48(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "XXconsultation_feeXX": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_49(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "CONSULTATION_FEE": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_50(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "XXavailable_daysXX": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_51(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "AVAILABLE_DAYS": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_52(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "XXhoursXX": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_53(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "HOURS": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_54(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "XXroomXX": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_55(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "ROOM": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_56(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_57(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "XXstatusXX": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_58(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "STATUS": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_59(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "XXnot_foundXX",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_60(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "NOT_FOUND",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_61(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "XXmessageXX": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_62(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "MESSAGE": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_63(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "XXdoctorsXX": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_64(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "DOCTORS": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_65(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "XXstatusXX": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_66(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "STATUS": "success",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_67(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "XXsuccessXX",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_68(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "SUCCESS",
        "count": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_69(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "XXcountXX": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_70(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "COUNT": len(matched),
        "doctors": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_71(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "XXdoctorsXX": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_72(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "DOCTORS": matched[:5],  # Result limit to prevent token blowup
    }


async def x_search_doctors__mutmut_73(
    db: AsyncSession,
    specialty: Optional[str] = None,
    name: Optional[str] = None,
    day_of_week: Optional[str] = None,
) -> Dict[str, Any]:
    """Search available doctors using parameterized queries via the ORM layer."""
    query = select(Doctor).options(selectinload(Doctor.user)).where(Doctor.is_available == True)
    
    if specialty:
        query = query.where(Doctor.specialty.ilike(f"%{specialty}%"))
    if day_of_week:
        query = query.where(Doctor.available_days.ilike(f"%{day_of_week}%"))
        
    result = await db.execute(query)
    doctors = result.scalars().all()
    
    clean_name = None
    if name:
        import re
        clean_name = re.sub(r"^(?:dr\.?|doctor)\s+", "", name.strip(), flags=re.IGNORECASE).strip()

    matched = []
    for d in doctors:
        doc_name = d.user.full_name if d.user else "Unknown Doctor"
        if clean_name and clean_name.lower() not in doc_name.lower():
            continue
        matched.append({
            "doctor_id": d.id,
            "name": doc_name,
            "specialty": d.specialty,
            "qualifications": d.qualifications,
            "consultation_fee": f"${d.consultation_fee:.2f}",
            "available_days": d.available_days,
            "hours": f"{d.available_time_start} - {d.available_time_end}",
            "room": d.room_number,
        })
        
    if not matched:
        return {
            "status": "not_found",
            "message": f"No doctors found matching criteria (specialty={specialty}, name={name}, day={day_of_week}).",
            "doctors": [],
        }
        
    return {
        "status": "success",
        "count": len(matched),
        "doctors": matched[:6],  # Result limit to prevent token blowup
    }

mutants_x_search_doctors__mutmut['_mutmut_orig'] = x_search_doctors__mutmut_orig # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_1'] = x_search_doctors__mutmut_1 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_2'] = x_search_doctors__mutmut_2 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_3'] = x_search_doctors__mutmut_3 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_4'] = x_search_doctors__mutmut_4 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_5'] = x_search_doctors__mutmut_5 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_6'] = x_search_doctors__mutmut_6 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_7'] = x_search_doctors__mutmut_7 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_8'] = x_search_doctors__mutmut_8 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_9'] = x_search_doctors__mutmut_9 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_10'] = x_search_doctors__mutmut_10 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_11'] = x_search_doctors__mutmut_11 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_12'] = x_search_doctors__mutmut_12 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_13'] = x_search_doctors__mutmut_13 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_14'] = x_search_doctors__mutmut_14 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_15'] = x_search_doctors__mutmut_15 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_16'] = x_search_doctors__mutmut_16 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_17'] = x_search_doctors__mutmut_17 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_18'] = x_search_doctors__mutmut_18 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_19'] = x_search_doctors__mutmut_19 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_20'] = x_search_doctors__mutmut_20 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_21'] = x_search_doctors__mutmut_21 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_22'] = x_search_doctors__mutmut_22 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_23'] = x_search_doctors__mutmut_23 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_24'] = x_search_doctors__mutmut_24 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_25'] = x_search_doctors__mutmut_25 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_26'] = x_search_doctors__mutmut_26 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_27'] = x_search_doctors__mutmut_27 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_28'] = x_search_doctors__mutmut_28 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_29'] = x_search_doctors__mutmut_29 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_30'] = x_search_doctors__mutmut_30 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_31'] = x_search_doctors__mutmut_31 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_32'] = x_search_doctors__mutmut_32 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_33'] = x_search_doctors__mutmut_33 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_34'] = x_search_doctors__mutmut_34 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_35'] = x_search_doctors__mutmut_35 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_36'] = x_search_doctors__mutmut_36 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_37'] = x_search_doctors__mutmut_37 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_38'] = x_search_doctors__mutmut_38 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_39'] = x_search_doctors__mutmut_39 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_40'] = x_search_doctors__mutmut_40 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_41'] = x_search_doctors__mutmut_41 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_42'] = x_search_doctors__mutmut_42 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_43'] = x_search_doctors__mutmut_43 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_44'] = x_search_doctors__mutmut_44 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_45'] = x_search_doctors__mutmut_45 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_46'] = x_search_doctors__mutmut_46 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_47'] = x_search_doctors__mutmut_47 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_48'] = x_search_doctors__mutmut_48 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_49'] = x_search_doctors__mutmut_49 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_50'] = x_search_doctors__mutmut_50 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_51'] = x_search_doctors__mutmut_51 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_52'] = x_search_doctors__mutmut_52 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_53'] = x_search_doctors__mutmut_53 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_54'] = x_search_doctors__mutmut_54 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_55'] = x_search_doctors__mutmut_55 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_56'] = x_search_doctors__mutmut_56 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_57'] = x_search_doctors__mutmut_57 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_58'] = x_search_doctors__mutmut_58 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_59'] = x_search_doctors__mutmut_59 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_60'] = x_search_doctors__mutmut_60 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_61'] = x_search_doctors__mutmut_61 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_62'] = x_search_doctors__mutmut_62 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_63'] = x_search_doctors__mutmut_63 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_64'] = x_search_doctors__mutmut_64 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_65'] = x_search_doctors__mutmut_65 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_66'] = x_search_doctors__mutmut_66 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_67'] = x_search_doctors__mutmut_67 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_68'] = x_search_doctors__mutmut_68 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_69'] = x_search_doctors__mutmut_69 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_70'] = x_search_doctors__mutmut_70 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_71'] = x_search_doctors__mutmut_71 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_72'] = x_search_doctors__mutmut_72 # type: ignore # mutmut generated
mutants_x_search_doctors__mutmut['x_search_doctors__mutmut_73'] = x_search_doctors__mutmut_73 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_doctor_profile__mutmut)
async def get_doctor_profile(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_orig(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_1(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = None
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_2(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        None
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_3(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(None)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_4(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(None).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_5(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(None).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_6(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(None)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_7(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id != doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_8(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = None
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_9(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_10(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "XXstatusXX": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_11(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "STATUS": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_12(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "XXsuccessXX",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_13(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "SUCCESS",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_14(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "XXdoctor_idXX": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_15(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "DOCTOR_ID": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_16(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "XXnameXX": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_17(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "NAME": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_18(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if (doctor.user) and False else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_19(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if (doctor.user) or True else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_20(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "XXUnknown DoctorXX",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_21(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "unknown doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_22(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "UNKNOWN DOCTOR",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_23(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "XXspecialtyXX": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_24(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "SPECIALTY": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_25(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "XXqualificationsXX": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_26(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "QUALIFICATIONS": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_27(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "XXbioXX": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_28(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "BIO": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_29(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "XXconsultation_feeXX": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_30(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "CONSULTATION_FEE": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_31(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "XXavailable_daysXX": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_32(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "AVAILABLE_DAYS": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_33(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "XXavailable_hoursXX": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_34(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "AVAILABLE_HOURS": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_35(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "XXroom_numberXX": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_36(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "ROOM_NUMBER": doctor.room_number,
        "accepting_patients": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_37(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "XXaccepting_patientsXX": doctor.is_available,
    }


async def x_get_doctor_profile__mutmut_38(db: AsyncSession, doctor_id: int) -> Dict[str, Any]:
    """Retrieve verified profile information for a specific doctor by ID."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} does not exist in PulseCare records.",
        }
        
    return {
        "status": "success",
        "doctor_id": doctor.id,
        "name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "qualifications": doctor.qualifications,
        "bio": doctor.bio,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "available_days": doctor.available_days,
        "available_hours": f"{doctor.available_time_start} - {doctor.available_time_end}",
        "room_number": doctor.room_number,
        "ACCEPTING_PATIENTS": doctor.is_available,
    }

mutants_x_get_doctor_profile__mutmut['_mutmut_orig'] = x_get_doctor_profile__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_1'] = x_get_doctor_profile__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_2'] = x_get_doctor_profile__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_3'] = x_get_doctor_profile__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_4'] = x_get_doctor_profile__mutmut_4 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_5'] = x_get_doctor_profile__mutmut_5 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_6'] = x_get_doctor_profile__mutmut_6 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_7'] = x_get_doctor_profile__mutmut_7 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_8'] = x_get_doctor_profile__mutmut_8 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_9'] = x_get_doctor_profile__mutmut_9 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_10'] = x_get_doctor_profile__mutmut_10 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_11'] = x_get_doctor_profile__mutmut_11 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_12'] = x_get_doctor_profile__mutmut_12 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_13'] = x_get_doctor_profile__mutmut_13 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_14'] = x_get_doctor_profile__mutmut_14 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_15'] = x_get_doctor_profile__mutmut_15 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_16'] = x_get_doctor_profile__mutmut_16 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_17'] = x_get_doctor_profile__mutmut_17 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_18'] = x_get_doctor_profile__mutmut_18 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_19'] = x_get_doctor_profile__mutmut_19 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_20'] = x_get_doctor_profile__mutmut_20 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_21'] = x_get_doctor_profile__mutmut_21 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_22'] = x_get_doctor_profile__mutmut_22 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_23'] = x_get_doctor_profile__mutmut_23 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_24'] = x_get_doctor_profile__mutmut_24 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_25'] = x_get_doctor_profile__mutmut_25 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_26'] = x_get_doctor_profile__mutmut_26 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_27'] = x_get_doctor_profile__mutmut_27 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_28'] = x_get_doctor_profile__mutmut_28 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_29'] = x_get_doctor_profile__mutmut_29 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_30'] = x_get_doctor_profile__mutmut_30 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_31'] = x_get_doctor_profile__mutmut_31 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_32'] = x_get_doctor_profile__mutmut_32 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_33'] = x_get_doctor_profile__mutmut_33 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_34'] = x_get_doctor_profile__mutmut_34 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_35'] = x_get_doctor_profile__mutmut_35 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_36'] = x_get_doctor_profile__mutmut_36 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_37'] = x_get_doctor_profile__mutmut_37 # type: ignore # mutmut generated
mutants_x_get_doctor_profile__mutmut['x_get_doctor_profile__mutmut_38'] = x_get_doctor_profile__mutmut_38 # type: ignore # mutmut generated


async def get_doctor_availability(
    db: AsyncSession,
    doctor_id: int,
    date_str: Optional[str] = None,
) -> Dict[str, Any]:
    """Check working schedule and booked appointment slots for a doctor."""
    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    # Query already scheduled appointments on date
    booked_times = []
    if date_str:
        appts_res = await db.execute(
            select(Appointment).where(
                Appointment.doctor_id == doctor_id,
                Appointment.appointment_date == date_str,
                Appointment.status == AppointmentStatus.SCHEDULED,
            )
        )
        booked = appts_res.scalars().all()
        booked_times = [b.appointment_time for b in booked]

    return {
        "status": "success",
        "doctor_id": doctor.id,
        "doctor_name": doctor.user.full_name if doctor.user else "Unknown Doctor",
        "specialty": doctor.specialty,
        "available_days": doctor.available_days,
        "daily_hours": f"{doctor.available_time_start} to {doctor.available_time_end}",
        "date_queried": date_str or "general schedule",
        "already_booked_slots": booked_times,
        "booking_instruction": "Appointments must be confirmed through the PulseCare booking interface.",
    }

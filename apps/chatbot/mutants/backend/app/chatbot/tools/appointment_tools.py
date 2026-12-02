from typing import Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from backend.app.core.config import settings
from backend.app.models.appointment import Appointment
from backend.app.models.doctor import Doctor
from backend.app.models.user import User
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_get_my_appointments__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_my_appointments__mutmut)
async def get_my_appointments(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_orig(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_1(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_2(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "XXstatusXX": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_3(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "STATUS": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_4(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "XXunauthorizedXX",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_5(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "UNAUTHORIZED",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_6(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "XXmessageXX": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_7(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "MESSAGE": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_8(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "XXYou must be logged in to view your appointments. Please sign in to your PulseCare account.XX",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_9(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "you must be logged in to view your appointments. please sign in to your pulsecare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_10(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "YOU MUST BE LOGGED IN TO VIEW YOUR APPOINTMENTS. PLEASE SIGN IN TO YOUR PULSECARE ACCOUNT.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_11(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "XXappointmentsXX": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_12(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "APPOINTMENTS": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_13(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = None
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_14(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        None
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_15(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(None, Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_16(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), None)
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_17(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_18(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), )
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_19(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(None)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_20(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(None)
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_21(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(None)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_22(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(None))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_23(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(None).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_24(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id != current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_25(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = None

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_26(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_27(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = None
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_28(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = None
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_29(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) and False else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_30(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) or True else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_31(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor or a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_32(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "XXPulseCare DoctorXX"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_33(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "pulsecare doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_34(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PULSECARE DOCTOR"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_35(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append(None)

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_36(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "XXappointment_idXX": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_37(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "APPOINTMENT_ID": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_38(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "XXdoctorXX": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_39(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "DOCTOR": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_40(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "XXspecialtyXX": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_41(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "SPECIALTY": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_42(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if (a.doctor) and False else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_43(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if (a.doctor) or True else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_44(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "XXGeneralXX",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_45(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "general",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_46(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "GENERAL",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_47(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "XXroomXX": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_48(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "ROOM": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_49(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if (a.doctor) and False else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_50(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if (a.doctor) or True else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_51(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "XXClinicXX",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_52(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_53(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "CLINIC",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_54(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "XXdateXX": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_55(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "DATE": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_56(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "XXtimeXX": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_57(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "TIME": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_58(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "XXstatusXX": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_59(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "STATUS": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_60(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "XXreasonXX": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_61(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "REASON": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_62(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "XXnotesXX": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_63(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "NOTES": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_64(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes and "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_65(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "XXXX",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_66(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "XXstatusXX": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_67(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "STATUS": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_68(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "XXsuccessXX",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_69(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "SUCCESS",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_70(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "XXpatient_nameXX": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_71(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "PATIENT_NAME": current_user.full_name,
        "count": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_72(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "XXcountXX": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_73(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "COUNT": len(appts_list),
        "appointments": appts_list,
    }


async def x_get_my_appointments__mutmut_74(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "XXappointmentsXX": appts_list,
    }


async def x_get_my_appointments__mutmut_75(
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Retrieve appointments for the authenticated patient.
    STRICT SECURITY RULE: The patient ID is ALWAYS extracted from current_user.
    User prompt text is NEVER trusted for identity.
    """
    if not current_user:
        return {
            "status": "unauthorized",
            "message": "You must be logged in to view your appointments. Please sign in to your PulseCare account.",
            "appointments": [],
        }

    result = await db.execute(
        select(Appointment)
        .options(selectinload(Appointment.doctor).selectinload(Doctor.user))
        .where(Appointment.patient_id == current_user.id)
        .order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc())
    )
    appointments = result.scalars().all()

    if not appointments:
        return {
            "status": "success",
            "message": f"Hello {current_user.full_name}, you currently have no scheduled appointments.",
            "patient_name": current_user.full_name,
            "appointments": [],
        }

    appts_list = []
    for a in appointments:
        doc_name = a.doctor.user.full_name if (a.doctor and a.doctor.user) else "PulseCare Doctor"
        appts_list.append({
            "appointment_id": a.id,
            "doctor": doc_name,
            "specialty": a.doctor.specialty if a.doctor else "General",
            "room": a.doctor.room_number if a.doctor else "Clinic",
            "date": a.appointment_date,
            "time": a.appointment_time,
            "status": a.status.value,
            "reason": a.reason,
            "notes": a.notes or "",
        })

    return {
        "status": "success",
        "patient_name": current_user.full_name,
        "count": len(appts_list),
        "APPOINTMENTS": appts_list,
    }

mutants_x_get_my_appointments__mutmut['_mutmut_orig'] = x_get_my_appointments__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_1'] = x_get_my_appointments__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_2'] = x_get_my_appointments__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_3'] = x_get_my_appointments__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_4'] = x_get_my_appointments__mutmut_4 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_5'] = x_get_my_appointments__mutmut_5 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_6'] = x_get_my_appointments__mutmut_6 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_7'] = x_get_my_appointments__mutmut_7 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_8'] = x_get_my_appointments__mutmut_8 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_9'] = x_get_my_appointments__mutmut_9 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_10'] = x_get_my_appointments__mutmut_10 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_11'] = x_get_my_appointments__mutmut_11 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_12'] = x_get_my_appointments__mutmut_12 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_13'] = x_get_my_appointments__mutmut_13 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_14'] = x_get_my_appointments__mutmut_14 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_15'] = x_get_my_appointments__mutmut_15 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_16'] = x_get_my_appointments__mutmut_16 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_17'] = x_get_my_appointments__mutmut_17 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_18'] = x_get_my_appointments__mutmut_18 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_19'] = x_get_my_appointments__mutmut_19 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_20'] = x_get_my_appointments__mutmut_20 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_21'] = x_get_my_appointments__mutmut_21 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_22'] = x_get_my_appointments__mutmut_22 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_23'] = x_get_my_appointments__mutmut_23 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_24'] = x_get_my_appointments__mutmut_24 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_25'] = x_get_my_appointments__mutmut_25 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_26'] = x_get_my_appointments__mutmut_26 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_27'] = x_get_my_appointments__mutmut_27 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_28'] = x_get_my_appointments__mutmut_28 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_29'] = x_get_my_appointments__mutmut_29 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_30'] = x_get_my_appointments__mutmut_30 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_31'] = x_get_my_appointments__mutmut_31 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_32'] = x_get_my_appointments__mutmut_32 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_33'] = x_get_my_appointments__mutmut_33 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_34'] = x_get_my_appointments__mutmut_34 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_35'] = x_get_my_appointments__mutmut_35 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_36'] = x_get_my_appointments__mutmut_36 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_37'] = x_get_my_appointments__mutmut_37 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_38'] = x_get_my_appointments__mutmut_38 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_39'] = x_get_my_appointments__mutmut_39 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_40'] = x_get_my_appointments__mutmut_40 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_41'] = x_get_my_appointments__mutmut_41 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_42'] = x_get_my_appointments__mutmut_42 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_43'] = x_get_my_appointments__mutmut_43 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_44'] = x_get_my_appointments__mutmut_44 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_45'] = x_get_my_appointments__mutmut_45 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_46'] = x_get_my_appointments__mutmut_46 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_47'] = x_get_my_appointments__mutmut_47 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_48'] = x_get_my_appointments__mutmut_48 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_49'] = x_get_my_appointments__mutmut_49 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_50'] = x_get_my_appointments__mutmut_50 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_51'] = x_get_my_appointments__mutmut_51 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_52'] = x_get_my_appointments__mutmut_52 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_53'] = x_get_my_appointments__mutmut_53 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_54'] = x_get_my_appointments__mutmut_54 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_55'] = x_get_my_appointments__mutmut_55 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_56'] = x_get_my_appointments__mutmut_56 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_57'] = x_get_my_appointments__mutmut_57 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_58'] = x_get_my_appointments__mutmut_58 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_59'] = x_get_my_appointments__mutmut_59 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_60'] = x_get_my_appointments__mutmut_60 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_61'] = x_get_my_appointments__mutmut_61 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_62'] = x_get_my_appointments__mutmut_62 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_63'] = x_get_my_appointments__mutmut_63 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_64'] = x_get_my_appointments__mutmut_64 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_65'] = x_get_my_appointments__mutmut_65 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_66'] = x_get_my_appointments__mutmut_66 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_67'] = x_get_my_appointments__mutmut_67 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_68'] = x_get_my_appointments__mutmut_68 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_69'] = x_get_my_appointments__mutmut_69 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_70'] = x_get_my_appointments__mutmut_70 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_71'] = x_get_my_appointments__mutmut_71 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_72'] = x_get_my_appointments__mutmut_72 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_73'] = x_get_my_appointments__mutmut_73 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_74'] = x_get_my_appointments__mutmut_74 # type: ignore # mutmut generated
mutants_x_get_my_appointments__mutmut['x_get_my_appointments__mutmut_75'] = x_get_my_appointments__mutmut_75 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_propose_appointment_booking__mutmut)
async def propose_appointment_booking(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_orig(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_1(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_2(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = None
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_3(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        None
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_4(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(None)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_5(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(None).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_6(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(None).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_7(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(None)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_8(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id != doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_9(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = None
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_10(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_11(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = None
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_12(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if (doctor.user) and False else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_13(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if (doctor.user) or True else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_14(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "XXDoctorXX"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_15(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_16(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "DOCTOR"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_17(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = None
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_18(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link = f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_19(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link -= f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_20(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "XXstatusXX": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_21(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "STATUS": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_22(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "XXproposalXX",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_23(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "PROPOSAL",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_24(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "XXmessageXX": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_25(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "MESSAGE": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_26(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "XXdoctor_nameXX": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_27(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "DOCTOR_NAME": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_28(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "XXspecialtyXX": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_29(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "SPECIALTY": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_30(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "XXconsultation_feeXX": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_31(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "CONSULTATION_FEE": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_32(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "XXsuggested_dateXX": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_33(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "SUGGESTED_DATE": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_34(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date and "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_35(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "XXSelect in portalXX",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_36(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_37(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "SELECT IN PORTAL",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_38(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "XXsuggested_timeXX": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_39(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "SUGGESTED_TIME": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_40(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time and "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_41(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "XXSelect in portalXX",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_42(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "select in portal",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_43(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "SELECT IN PORTAL",
        "booking_url": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_44(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "XXbooking_urlXX": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_45(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "BOOKING_URL": deep_link,
        "requires_confirmation": True,
    }


async def x_propose_appointment_booking__mutmut_46(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "XXrequires_confirmationXX": True,
    }


async def x_propose_appointment_booking__mutmut_47(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "REQUIRES_CONFIRMATION": True,
    }


async def x_propose_appointment_booking__mutmut_48(
    db: AsyncSession,
    doctor_id: int,
    preferred_date: Optional[str] = None,
    preferred_time: Optional[str] = None,
    reason: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate an appointment proposal with a secure deep link to the booking interface.
    NON-DESTRUCTIVE: This tool NEVER alters the database or commits bookings automatically.
    """
    if not settings.FEATURE_PROPOSE_BOOKING:
        return {
            "status": "disabled",
            "message": "Appointment booking proposals are currently disabled in system configuration.",
        }

    result = await db.execute(
        select(Doctor).options(selectinload(Doctor.user)).where(Doctor.id == doctor_id)
    )
    doctor = result.scalars().first()
    if not doctor:
        return {
            "status": "not_found",
            "message": f"Doctor with ID {doctor_id} not found.",
        }

    doc_name = doctor.user.full_name if doctor.user else "Doctor"
    deep_link = f"/portal/appointments/book?doctorId={doctor_id}"
    if preferred_date:
        deep_link += f"&date={preferred_date}"
    if preferred_time:
        deep_link += f"&time={preferred_time}"

    return {
        "status": "proposal",
        "message": f"To schedule your visit with {doc_name} ({doctor.specialty}), please confirm through our official appointment interface.",
        "doctor_name": doc_name,
        "specialty": doctor.specialty,
        "consultation_fee": f"${doctor.consultation_fee:.2f}",
        "suggested_date": preferred_date or "Select in portal",
        "suggested_time": preferred_time or "Select in portal",
        "booking_url": deep_link,
        "requires_confirmation": False,
    }

mutants_x_propose_appointment_booking__mutmut['_mutmut_orig'] = x_propose_appointment_booking__mutmut_orig # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_1'] = x_propose_appointment_booking__mutmut_1 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_2'] = x_propose_appointment_booking__mutmut_2 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_3'] = x_propose_appointment_booking__mutmut_3 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_4'] = x_propose_appointment_booking__mutmut_4 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_5'] = x_propose_appointment_booking__mutmut_5 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_6'] = x_propose_appointment_booking__mutmut_6 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_7'] = x_propose_appointment_booking__mutmut_7 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_8'] = x_propose_appointment_booking__mutmut_8 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_9'] = x_propose_appointment_booking__mutmut_9 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_10'] = x_propose_appointment_booking__mutmut_10 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_11'] = x_propose_appointment_booking__mutmut_11 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_12'] = x_propose_appointment_booking__mutmut_12 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_13'] = x_propose_appointment_booking__mutmut_13 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_14'] = x_propose_appointment_booking__mutmut_14 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_15'] = x_propose_appointment_booking__mutmut_15 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_16'] = x_propose_appointment_booking__mutmut_16 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_17'] = x_propose_appointment_booking__mutmut_17 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_18'] = x_propose_appointment_booking__mutmut_18 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_19'] = x_propose_appointment_booking__mutmut_19 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_20'] = x_propose_appointment_booking__mutmut_20 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_21'] = x_propose_appointment_booking__mutmut_21 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_22'] = x_propose_appointment_booking__mutmut_22 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_23'] = x_propose_appointment_booking__mutmut_23 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_24'] = x_propose_appointment_booking__mutmut_24 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_25'] = x_propose_appointment_booking__mutmut_25 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_26'] = x_propose_appointment_booking__mutmut_26 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_27'] = x_propose_appointment_booking__mutmut_27 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_28'] = x_propose_appointment_booking__mutmut_28 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_29'] = x_propose_appointment_booking__mutmut_29 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_30'] = x_propose_appointment_booking__mutmut_30 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_31'] = x_propose_appointment_booking__mutmut_31 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_32'] = x_propose_appointment_booking__mutmut_32 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_33'] = x_propose_appointment_booking__mutmut_33 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_34'] = x_propose_appointment_booking__mutmut_34 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_35'] = x_propose_appointment_booking__mutmut_35 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_36'] = x_propose_appointment_booking__mutmut_36 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_37'] = x_propose_appointment_booking__mutmut_37 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_38'] = x_propose_appointment_booking__mutmut_38 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_39'] = x_propose_appointment_booking__mutmut_39 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_40'] = x_propose_appointment_booking__mutmut_40 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_41'] = x_propose_appointment_booking__mutmut_41 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_42'] = x_propose_appointment_booking__mutmut_42 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_43'] = x_propose_appointment_booking__mutmut_43 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_44'] = x_propose_appointment_booking__mutmut_44 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_45'] = x_propose_appointment_booking__mutmut_45 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_46'] = x_propose_appointment_booking__mutmut_46 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_47'] = x_propose_appointment_booking__mutmut_47 # type: ignore # mutmut generated
mutants_x_propose_appointment_booking__mutmut['x_propose_appointment_booking__mutmut_48'] = x_propose_appointment_booking__mutmut_48 # type: ignore # mutmut generated

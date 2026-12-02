import asyncio
import logging
from typing import Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models.user import User
from backend.app.chatbot.tools.schemas import (
    SearchDoctorsInput,
    DoctorProfileInput,
    DoctorAvailabilityInput,
    ListServicesInput,
    GetMyAppointmentsInput,
    LookupMedicineInput,
    HandoffToTriageInput,
    ProposeAppointmentBookingInput,
)
from backend.app.chatbot.tools.doctor_tools import (
    search_doctors,
    get_doctor_profile,
    get_doctor_availability,
)
from backend.app.chatbot.tools.service_tools import list_services
from backend.app.chatbot.tools.appointment_tools import (
    get_my_appointments,
    propose_appointment_booking,
)
from backend.app.chatbot.tools.medicine_tools import lookup_medicine
from backend.app.chatbot.tools.triage_tools import handoff_to_triage

logger = logging.getLogger("pulsecare.chatbot.tools")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_execute_tool__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_execute_tool__mutmut)
async def execute_tool(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_orig(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_1(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 7.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_2(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(None)
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_3(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name != "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_4(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "XXsearch_doctorsXX":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_5(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "SEARCH_DOCTORS":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_6(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name != "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_7(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "XXget_doctor_profileXX":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_8(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "GET_DOCTOR_PROFILE":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_9(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name != "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_10(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "XXget_doctor_availabilityXX":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_11(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "GET_DOCTOR_AVAILABILITY":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_12(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name != "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_13(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "XXlist_servicesXX":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_14(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "LIST_SERVICES":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_15(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name != "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_16(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "XXget_my_appointmentsXX":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_17(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "GET_MY_APPOINTMENTS":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_18(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name != "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_19(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "XXlookup_medicineXX":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_20(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "LOOKUP_MEDICINE":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_21(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = None
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_22(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = None
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_23(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=None, name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_24(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=None)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_25(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(name=validated.name)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_26(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_27(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(None, timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_28(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, timeout=None)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_29(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(timeout=timeout_seconds)

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }


async def x_execute_tool__mutmut_30(
    tool_name: str,
    tool_args: Dict[str, Any],
    db: AsyncSession,
    current_user: Optional[User] = None,
    timeout_seconds: float = 6.0,
) -> Dict[str, Any]:
    """
    Safely execute a tool with strict Pydantic validation, timeouts,
    server-side authorization, and structured error handling.
    """
    logger.info(f"Executing tool: {tool_name}")
    try:
        if tool_name == "search_doctors":
            validated = SearchDoctorsInput(**tool_args)
            coro = search_doctors(
                db=db,
                specialty=validated.specialty,
                name=validated.name,
                day_of_week=validated.day_of_week,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_profile":
            validated = DoctorProfileInput(**tool_args)
            coro = get_doctor_profile(db=db, doctor_id=validated.doctor_id)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_doctor_availability":
            validated = DoctorAvailabilityInput(**tool_args)
            coro = get_doctor_availability(
                db=db,
                doctor_id=validated.doctor_id,
                date_str=validated.date_str,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "list_services":
            validated = ListServicesInput(**tool_args)
            coro = list_services(db=db, department=validated.department)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "get_my_appointments":
            # Strict authorization: identity taken ONLY from authenticated current_user
            coro = get_my_appointments(db=db, current_user=current_user)
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "lookup_medicine":
            validated = LookupMedicineInput(**tool_args)
            coro = lookup_medicine(db=db, name=validated.name)
            return await asyncio.wait_for(coro, )

        elif tool_name == "handoff_to_triage":
            validated = HandoffToTriageInput(**tool_args)
            coro = handoff_to_triage(
                db=db,
                current_user=current_user,
                symptom_text=validated.symptom_text,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        elif tool_name == "propose_appointment_booking":
            validated = ProposeAppointmentBookingInput(**tool_args)
            coro = propose_appointment_booking(
                db=db,
                doctor_id=validated.doctor_id,
                preferred_date=validated.preferred_date,
                preferred_time=validated.preferred_time,
                reason=validated.reason,
            )
            return await asyncio.wait_for(coro, timeout=timeout_seconds)

        else:
            return {
                "status": "error",
                "message": f"Unknown tool: '{tool_name}'",
            }

    except asyncio.TimeoutError:
        logger.error(f"Timeout executing tool {tool_name}")
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' timed out after {timeout_seconds} seconds.",
        }
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}", exc_info=True)
        return {
            "status": "error",
            "message": f"Could not complete {tool_name}: {str(e)}",
        }

mutants_x_execute_tool__mutmut['_mutmut_orig'] = x_execute_tool__mutmut_orig # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_1'] = x_execute_tool__mutmut_1 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_2'] = x_execute_tool__mutmut_2 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_3'] = x_execute_tool__mutmut_3 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_4'] = x_execute_tool__mutmut_4 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_5'] = x_execute_tool__mutmut_5 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_6'] = x_execute_tool__mutmut_6 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_7'] = x_execute_tool__mutmut_7 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_8'] = x_execute_tool__mutmut_8 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_9'] = x_execute_tool__mutmut_9 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_10'] = x_execute_tool__mutmut_10 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_11'] = x_execute_tool__mutmut_11 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_12'] = x_execute_tool__mutmut_12 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_13'] = x_execute_tool__mutmut_13 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_14'] = x_execute_tool__mutmut_14 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_15'] = x_execute_tool__mutmut_15 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_16'] = x_execute_tool__mutmut_16 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_17'] = x_execute_tool__mutmut_17 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_18'] = x_execute_tool__mutmut_18 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_19'] = x_execute_tool__mutmut_19 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_20'] = x_execute_tool__mutmut_20 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_21'] = x_execute_tool__mutmut_21 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_22'] = x_execute_tool__mutmut_22 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_23'] = x_execute_tool__mutmut_23 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_24'] = x_execute_tool__mutmut_24 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_25'] = x_execute_tool__mutmut_25 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_26'] = x_execute_tool__mutmut_26 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_27'] = x_execute_tool__mutmut_27 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_28'] = x_execute_tool__mutmut_28 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_29'] = x_execute_tool__mutmut_29 # type: ignore # mutmut generated
mutants_x_execute_tool__mutmut['x_execute_tool__mutmut_30'] = x_execute_tool__mutmut_30 # type: ignore # mutmut generated

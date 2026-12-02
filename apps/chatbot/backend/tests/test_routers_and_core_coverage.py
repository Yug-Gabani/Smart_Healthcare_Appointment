import sys
import types
import uuid
from datetime import timedelta

import httpx
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import delete

from backend.app.core import database
from backend.app.core.config import Settings, settings
from backend.app.core.deps import (
    get_current_admin,
    get_current_doctor,
    get_current_patient,
    get_current_user,
    get_optional_current_user,
)
from backend.app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from backend.app.main import app
from backend.app.models.appointment import Appointment
from backend.app.models.chatbot import KnowledgeDocumentChunk
from backend.app.models.doctor import Doctor
from backend.app.models.user import User, UserRole
from backend.app.routers import documents as documents_router


def _async_client() -> httpx.AsyncClient:
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")


async def _login(client: httpx.AsyncClient, email: str, password: str = "hashed") -> dict:
    resp = await client.post("/api/auth/login", json={"email": email, "password": password})
    assert resp.status_code == 200, resp.text
    return resp.json()


def test_main_root_health_and_lifespan(tmp_path, monkeypatch):
    docs_dir = tmp_path / "lifespan_docs"
    monkeypatch.setattr(settings, "DOCUMENTS_ROOT", str(docs_dir))
    with TestClient(app) as client:
        root_resp = client.get("/")
        assert root_resp.status_code == 200
        assert root_resp.json()["docs"] == "/docs"

        health_resp = client.get("/health")
        assert health_resp.status_code == 200
        assert health_resp.json()["status"] == "healthy"
    assert docs_dir.is_dir()


def test_security_and_config_edge_cases():
    assert verify_password("secret", "malformed-hash-no-dollar") is False

    tok = create_access_token(subject="42", role="patient", expires_delta=timedelta(minutes=5))
    decoded = decode_access_token(tok)
    assert decoded is not None
    assert decoded["sub"] == "42"

    assert decode_access_token("not.a.valid.jwt") is None

    with pytest.raises(ValueError, match="SECRET_KEY"):
        Settings(
            ENVIRONMENT="production",
            SECRET_KEY="pulsecare-production-secret-key-default",
        )


async def test_database_get_db_rollback_and_reinit(monkeypatch):
    monkeypatch.setattr(database, "initialized", False)
    gen = database.get_db()
    session = await gen.__anext__()
    assert database.initialized is True
    assert session is not None
    with pytest.raises(RuntimeError, match="boom"):
        await gen.athrow(RuntimeError("boom"))


async def test_deps_auth_and_role_guards():
    async with database.AsyncSessionLocal() as db:
        # Missing / malformed / unknown sub / inactive tokens
        assert await get_optional_current_user(db=db, token=None) is None
        assert await get_optional_current_user(db=db, token="invalid") is None

        no_sub_tok = create_access_token(subject="1")
        # Build token without "sub"
        import jwt

        raw_no_sub = jwt.encode(
            {"role": "patient"}, settings.SECRET_KEY, algorithm=settings.ALGORITHM
        )
        assert await get_optional_current_user(db=db, token=raw_no_sub) is None

        missing_user_tok = create_access_token(subject="999999")
        assert await get_optional_current_user(db=db, token=missing_user_tok) is None

        inactive_email = f"inactive_{uuid.uuid4().hex[:8]}@example.com"
        admin_email = f"admin_{uuid.uuid4().hex[:8]}@example.com"
        inactive_user = User(
            email=inactive_email,
            full_name="Inactive User",
            hashed_password=hash_password("pass123"),
            role=UserRole.PATIENT,
            is_active=False,
        )
        admin_user = User(
            email=admin_email,
            full_name="Admin User",
            hashed_password=hash_password("pass123"),
            role=UserRole.ADMIN,
            is_active=True,
        )
        db.add_all([inactive_user, admin_user])
        await db.commit()
        await db.refresh(inactive_user)
        await db.refresh(admin_user)

        try:
            inactive_tok = create_access_token(subject=inactive_user.id, role="patient")
            assert await get_optional_current_user(db=db, token=inactive_tok) is None

            admin_tok = create_access_token(subject=admin_user.id, role="admin")
            found_admin = await get_optional_current_user(db=db, token=admin_tok)
            assert found_admin is not None and found_admin.id == admin_user.id

            with pytest.raises(HTTPException) as exc_401:
                await get_current_user(user=None)
            assert exc_401.value.status_code == 401
            assert (await get_current_user(user=admin_user)).id == admin_user.id

            # Role guards: patient, doctor, admin
            doctor_dummy = User(
                id=10, email="d@e.com", full_name="Doc", hashed_password="x", role=UserRole.DOCTOR
            )
            patient_dummy = User(
                id=11, email="p@e.com", full_name="Pat", hashed_password="x", role=UserRole.PATIENT
            )

            assert (await get_current_patient(patient_dummy)) is patient_dummy
            assert (await get_current_patient(admin_user)) is admin_user
            with pytest.raises(HTTPException) as exc_p:
                await get_current_patient(doctor_dummy)
            assert exc_p.value.status_code == 403

            assert (await get_current_doctor(doctor_dummy)) is doctor_dummy
            assert (await get_current_doctor(admin_user)) is admin_user
            with pytest.raises(HTTPException) as exc_d:
                await get_current_doctor(patient_dummy)
            assert exc_d.value.status_code == 403

            assert (await get_current_admin(admin_user)) is admin_user
            with pytest.raises(HTTPException) as exc_a:
                await get_current_admin(patient_dummy)
            assert exc_a.value.status_code == 403
        finally:
            await db.execute(delete(User).where(User.id.in_([inactive_user.id, admin_user.id])))
            await db.commit()


async def test_auth_router_register_login_me():
    async with _async_client() as client:
        unique_email = f"newuser_{uuid.uuid4().hex[:8]}@example.com"
        inactive_email = f"locked_{uuid.uuid4().hex[:8]}@example.com"

        # Register success
        reg = await client.post(
            "/api/auth/register",
            json={
                "email": unique_email.upper(),
                "password": "StrongPassword1!",
                "full_name": "New Tester",
                "phone": "555-0101",
            },
        )
        assert reg.status_code == 201, reg.text
        token = reg.json()["access_token"]
        created_user_id = reg.json()["user_id"]

        # Duplicate email
        dup = await client.post(
            "/api/auth/register",
            json={
                "email": unique_email,
                "password": "StrongPassword1!",
                "full_name": "New Tester",
            },
        )
        assert dup.status_code == 400

        # /me unauthenticated & authenticated
        assert (await client.get("/api/auth/me")).status_code == 401
        me = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert me.status_code == 200
        assert me.json()["email"] == unique_email

        # Login wrong password & non-existent user
        bad_pw = await client.post(
            "/api/auth/login", json={"email": unique_email, "password": "wrong-password"}
        )
        assert bad_pw.status_code == 401
        missing_u = await client.post(
            "/api/auth/login", json={"email": "nobody_here_123@example.com", "password": "x"}
        )
        assert missing_u.status_code == 401

        # Deactivated account -> 403
        async with database.AsyncSessionLocal() as db:
            locked = User(
                email=inactive_email,
                full_name="Locked User",
                hashed_password=hash_password("pw123"),
                role=UserRole.PATIENT,
                is_active=False,
            )
            db.add(locked)
            await db.commit()
            await db.refresh(locked)

        try:
            locked_resp = await client.post(
                "/api/auth/login", json={"email": inactive_email, "password": "pw123"}
            )
            assert locked_resp.status_code == 403
        finally:
            async with database.AsyncSessionLocal() as db:
                await db.execute(delete(User).where(User.id.in_([created_user_id, locked.id])))
                await db.commit()


async def test_doctors_and_services_routers():
    async with _async_client() as client:
        all_docs = await client.get("/api/doctors/")
        assert all_docs.status_code == 200
        docs = all_docs.json()
        assert len(docs) >= 1
        first_doc_id = docs[0]["id"]

        by_spec = await client.get("/api/doctors/", params={"specialty": "Cardi"})
        assert by_spec.status_code == 200
        assert len(by_spec.json()) >= 1

        by_search_hit = await client.get("/api/doctors/", params={"search": "Sarah"})
        assert by_search_hit.status_code == 200
        assert any("Sarah" in d["name"] for d in by_search_hit.json())

        by_search_miss = await client.get("/api/doctors/", params={"search": "NoSuchDoctorXYZ"})
        assert by_search_miss.status_code == 200
        assert by_search_miss.json() == []

        one_doc = await client.get(f"/api/doctors/{first_doc_id}")
        assert one_doc.status_code == 200
        assert one_doc.json()["id"] == first_doc_id

        missing_doc = await client.get("/api/doctors/999999")
        assert missing_doc.status_code == 404

        all_svcs = await client.get("/api/services/")
        assert all_svcs.status_code == 200
        assert len(all_svcs.json()) >= 1

        filtered_svcs = await client.get("/api/services/", params={"department": "Cardi"})
        assert filtered_svcs.status_code == 200
        assert len(filtered_svcs.json()) >= 1


async def test_appointments_router_crud_and_permissions():
    async with _async_client() as client:
        john_tok = (await _login(client, "john.doe@example.com"))["access_token"]
        jane_tok = (await _login(client, "jane.smith@example.com"))["access_token"]
        doc_tok = (await _login(client, "dr.sarah@example.com"))["access_token"]

        # Doctor cannot call patient-only /appointments/my
        assert (
            (await client.get("/api/appointments/my", headers={"Authorization": f"Bearer {doc_tok}"})).status_code
            == 403
        )

        my_appts = await client.get("/api/appointments/my", headers={"Authorization": f"Bearer {john_tok}"})
        assert my_appts.status_code == 200
        assert len(my_appts.json()) >= 1

        docs = (await client.get("/api/doctors/")).json()
        doc_id = docs[0]["id"]

        # Non-existent doctor -> 404
        bad_create = await client.post(
            "/api/appointments/",
            headers={"Authorization": f"Bearer {john_tok}"},
            json={
                "doctor_id": 999999,
                "appointment_date": "2026-12-20",
                "appointment_time": "10:30",
                "reason": "Routine follow-up",
            },
        )
        assert bad_create.status_code == 404

        created = await client.post(
            "/api/appointments/",
            headers={"Authorization": f"Bearer {john_tok}"},
            json={
                "doctor_id": doc_id,
                "appointment_date": "2026-12-22",
                "appointment_time": "11:00",
                "reason": "Router coverage test visit",
            },
        )
        assert created.status_code == 201, created.text
        appt_id = created.json()["id"]

        # Cancel non-existent -> 404
        assert (
            (
                await client.delete(
                    "/api/appointments/999999",
                    headers={"Authorization": f"Bearer {john_tok}"},
                )
            ).status_code
            == 404
        )

        # Jane cannot cancel John's appointment -> 403
        assert (
            (
                await client.delete(
                    f"/api/appointments/{appt_id}",
                    headers={"Authorization": f"Bearer {jane_tok}"},
                )
            ).status_code
            == 403
        )

        # Owner cancels -> 200
        cancelled = await client.delete(
            f"/api/appointments/{appt_id}",
            headers={"Authorization": f"Bearer {john_tok}"},
        )
        assert cancelled.status_code == 200
        assert cancelled.json()["id"] == appt_id

        # Clean up test appointment so seeded tests stay untouched
        async with database.AsyncSessionLocal() as db:
            await db.execute(delete(Appointment).where(Appointment.id == appt_id))
            await db.commit()


async def test_triage_router_all_severities_and_specialties():
    async with _async_client() as client:
        john_tok = (await _login(client, "john.doe@example.com"))["access_token"]

        # 1. Emergency (authenticated)
        em = await client.post(
            "/api/triage/assess",
            headers={"Authorization": f"Bearer {john_tok}"},
            json={"symptoms": "I have severe chest pain radiating to arm", "duration_days": 1},
        )
        assert em.status_code == 200
        assert em.json()["is_emergency"] is True
        assert em.json()["recommended_specialty"] == "Emergency Medicine"

        # 2. Urgent + Cardiology (guest)
        urg = await client.post(
            "/api/triage/assess",
            json={"symptoms": "High fever and heart palpitation", "duration_days": 3},
        )
        assert urg.status_code == 200
        assert urg.json()["severity_level"] == "urgent"
        assert urg.json()["recommended_specialty"] == "Cardiology"

        # 3. Urgent by duration >= 7 + Dermatology
        derm = await client.post(
            "/api/triage/assess",
            json={"symptoms": "Persistent skin rash with itching", "duration_days": 9},
        )
        assert derm.status_code == 200
        assert derm.json()["severity_level"] == "urgent"
        assert derm.json()["recommended_specialty"] == "Dermatology"

        # 4. Self-care + Neurology
        neuro = await client.post(
            "/api/triage/assess",
            json={"symptoms": "Mild headache and dizziness", "duration_days": 1},
        )
        assert neuro.status_code == 200
        assert neuro.json()["severity_level"] == "self_care"
        assert neuro.json()["recommended_specialty"] == "Neurology"

        # 5. Non-urgent + Orthopedics
        ortho = await client.post(
            "/api/triage/assess",
            json={"symptoms": "Knee joint stiffness after walking", "duration_days": 4},
        )
        assert ortho.status_code == 200
        assert ortho.json()["severity_level"] == "non_urgent"
        assert ortho.json()["recommended_specialty"] == "Orthopedics"

        # 6. Non-urgent + Pediatrics
        ped = await client.post(
            "/api/triage/assess",
            json={"symptoms": "Infant refusing bottle feeds", "duration_days": 4},
        )
        assert ped.status_code == 200
        assert ped.json()["recommended_specialty"] == "Pediatrics"

        # 7. General Medicine fallback
        gen = await client.post(
            "/api/triage/assess",
            json={"symptoms": "General tiredness and appetite loss", "duration_days": 4},
        )
        assert gen.status_code == 200
        assert gen.json()["recommended_specialty"] == "General Medicine"


async def test_documents_router_upload_list_delete_and_errors(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "DOCUMENTS_ROOT", str(tmp_path / "user_docs"))
    async with _async_client() as client:
        login_data = await _login(client, "john.doe@example.com")
        john_tok = login_data["access_token"]
        john_id = login_data["user_id"]
        headers = {"Authorization": f"Bearer {john_tok}"}

        # 1. Invalid file extension -> 400
        bad_ext = await client.post(
            "/api/documents/upload",
            headers=headers,
            files={"file": ("notes.txt", b"hello world", "text/plain")},
        )
        assert bad_ext.status_code == 400

        # 2. Missing pdfplumber -> 500 from _parse_pdf
        monkeypatch.setitem(sys.modules, "pdfplumber", None)
        with pytest.raises(HTTPException) as exc_500:
            documents_router._parse_pdf(str(tmp_path / "dummy.pdf"), "doc-1")
        assert exc_500.value.status_code == 500

        # 3. File too large -> 413
        monkeypatch.setattr(documents_router, "MAX_FILE_SIZE", 5)
        too_big = await client.post(
            "/api/documents/upload",
            headers=headers,
            files={"file": ("big.pdf", b"%PDF-1.4 payload exceeds five bytes", "application/pdf")},
        )
        assert too_big.status_code == 413

        # Restore size limit and install fake pdfplumber with one text page and one blank page
        monkeypatch.setattr(documents_router, "MAX_FILE_SIZE", 10 * 1024 * 1024)

        class _FakePage:
            def __init__(self, text):
                self._text = text

            def extract_text(self):
                return self._text

        class _FakePDF:
            def __init__(self):
                self.pages = [
                    _FakePage("Blood Pressure: 120/80 mmHg"),
                    _FakePage("   "),
                    _FakePage("Follow-up in 2 weeks."),
                ]

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

        fake_pdfplumber = types.SimpleNamespace(open=lambda _path: _FakePDF())
        monkeypatch.setitem(sys.modules, "pdfplumber", fake_pdfplumber)

        uploaded = await client.post(
            "/api/documents/upload",
            headers=headers,
            files={"file": ("lab_report.pdf", b"%PDF-1.4 fake bytes", "application/pdf")},
        )
        assert uploaded.status_code == 201, uploaded.text
        doc_id = uploaded.json()["doc_id"]
        assert uploaded.json()["pages"] == 2

        # List documents deduplicates doc_id across multiple pages
        listed = await client.get("/api/documents/", headers=headers)
        assert listed.status_code == 200
        assert sum(1 for d in listed.json() if d["doc_id"] == doc_id) == 1

        # Delete non-existent doc -> 404
        assert (
            await client.delete("/api/documents/nonexistent-doc-id", headers=headers)
        ).status_code == 404

        # Place a matching file and an unremovable directory named with doc_id to cover delete cleanup loop
        user_dir = tmp_path / "user_docs" / str(john_id)
        (user_dir / f"{doc_id}_named.pdf").write_bytes(b"copy")
        (user_dir / f"{doc_id}_subdir").mkdir(exist_ok=True)

        # Delete uploaded doc -> 200
        deleted = await client.delete(f"/api/documents/{doc_id}", headers=headers)
        assert deleted.status_code == 200
        assert deleted.json() == {"status": "deleted", "doc_id": doc_id}
        assert not (user_dir / f"{doc_id}_named.pdf").exists()

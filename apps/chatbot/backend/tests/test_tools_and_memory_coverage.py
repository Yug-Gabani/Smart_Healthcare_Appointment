import asyncio
import json
import time
import uuid

import httpx
import pytest
from sqlalchemy import delete
from sqlalchemy.future import select

from backend.app.chatbot import router as chatbot_router_mod
from backend.app.chatbot.memory import history as history_mod
from backend.app.chatbot.tools import medicine_tools, registry
from backend.app.chatbot.tools.appointment_tools import (
    get_my_appointments,
    propose_appointment_booking,
)
from backend.app.chatbot.tools.doctor_tools import (
    get_doctor_availability,
    get_doctor_profile,
    search_doctors,
)
from backend.app.chatbot.tools.service_tools import list_services
from backend.app.core.config import settings
from backend.app.core.database import AsyncSessionLocal
from backend.app.core.security import hash_password
from backend.app.main import app
from backend.app.models.chatbot import ChatMessage, ChatSession
from backend.app.models.doctor import Doctor
from backend.app.models.user import User, UserRole


def _async_client() -> httpx.AsyncClient:
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")


async def _login(client: httpx.AsyncClient, email: str, password: str = "hashed") -> dict:
    resp = await client.post("/api/auth/login", json={"email": email, "password": password})
    assert resp.status_code == 200, resp.text
    return resp.json()


async def test_medicine_tools_cache_and_external_openfda(monkeypatch):
    monkeypatch.setattr(medicine_tools, "_medicine_cache", {})
    async with AsyncSessionLocal() as db:
        # Internal DB hit
        internal = await medicine_tools.lookup_medicine(db, "Amoxicillin")
        assert internal["status"] == "found_internal"

        # Pre-populated valid cache hit
        medicine_tools._medicine_cache["ibuprofen"] = {
            "timestamp": time.time(),
            "data": {"status": "found_cached", "medicine_name": "Ibuprofen"},
        }
        cached = await medicine_tools.lookup_medicine(db, "Ibuprofen")
        assert cached["status"] == "found_cached"

        # Expired cache + FEATURE_EXTERNAL_MEDICINE_API=True -> OpenFDA success
        medicine_tools._medicine_cache["ibuprofen"] = {
            "timestamp": time.time() - (medicine_tools.CACHE_TTL_SECONDS + 10),
            "data": {"status": "stale"},
        }
        monkeypatch.setattr(settings, "FEATURE_EXTERNAL_MEDICINE_API", True)

        class _FakeHTTPResp:
            def __init__(self, status: int, body: dict):
                self.status = status
                self._raw = json.dumps(body).encode("utf-8")

            def read(self):
                return self._raw

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

        monkeypatch.setattr(
            medicine_tools.urllib.request,
            "urlopen",
            lambda _req, timeout=3.0: _FakeHTTPResp(
                200,
                {
                    "results": [
                        {
                            "indications_and_usage": ["Relieves mild pain."],
                            "warnings": ["Take with food."],
                            "adverse_reactions": ["Stomach upset."],
                        }
                    ]
                },
            ),
        )
        fda_ok = await medicine_tools.lookup_medicine(db, "Ibuprofen")
        assert fda_ok["status"] == "found_external"
        assert "ibuprofen" in medicine_tools._medicine_cache

        # Empty results -> not_found
        monkeypatch.setattr(
            medicine_tools.urllib.request,
            "urlopen",
            lambda _req, timeout=3.0: _FakeHTTPResp(200, {"results": []}),
        )
        assert (await medicine_tools.lookup_medicine(db, "UnknownDrugAlpha"))["status"] == "not_found"

        # Network exception -> falls through to not_found
        def _boom(_req, timeout=3.0):
            raise RuntimeError("network offline")

        monkeypatch.setattr(medicine_tools.urllib.request, "urlopen", _boom)
        assert (await medicine_tools.lookup_medicine(db, "UnknownDrugBeta"))["status"] == "not_found"


async def test_doctor_appointment_and_service_tools_branches(monkeypatch):
    async with AsyncSessionLocal() as db:
        # Doctor tools: day_of_week filter + not found + availability with/without date
        docs_res = await search_doctors(db, specialty="Cardi", day_of_week="Mon")
        assert docs_res["status"] in {"success", "not_found"}

        first_doc = (await db.execute(select(Doctor))).scalars().first()
        assert first_doc is not None

        assert (await get_doctor_profile(db, 999999))["status"] == "not_found"
        assert (await get_doctor_profile(db, first_doc.id))["status"] == "success"

        assert (await get_doctor_availability(db, 999999))["status"] == "not_found"
        avail_general = await get_doctor_availability(db, first_doc.id)
        assert avail_general["status"] == "success"
        avail_date = await get_doctor_availability(db, first_doc.id, date_str="2026-12-25")
        assert avail_date["status"] == "success"
        assert avail_date["date_queried"] == "2026-12-25"

        # Service tools
        svcs_ok = await list_services(db, department="Cardio")
        assert svcs_ok["status"] == "success"
        svcs_empty = await list_services(db, department="NoSuchDepartmentXYZ")
        assert svcs_empty["status"] == "not_found"

        # Appointment tools: unauthorized, empty patient, disabled proposal, not_found doctor, date+time
        assert (await get_my_appointments(db, None))["status"] == "unauthorized"

        temp_patient = User(
            email=f"noappt_{uuid.uuid4().hex[:8]}@example.com",
            full_name="No Appointments User",
            hashed_password=hash_password("pw"),
            role=UserRole.PATIENT,
        )
        db.add(temp_patient)
        await db.commit()
        await db.refresh(temp_patient)
        try:
            empty_appts = await get_my_appointments(db, temp_patient)
            assert empty_appts["status"] == "success"
            assert empty_appts["appointments"] == []
        finally:
            await db.execute(delete(User).where(User.id == temp_patient.id))
            await db.commit()

        prop_full = await propose_appointment_booking(
            db,
            doctor_id=first_doc.id,
            preferred_date="2026-12-28",
            preferred_time="09:30",
            reason="Annual checkup",
        )
        assert prop_full["status"] == "proposal"
        assert "date=2026-12-28" in prop_full["booking_url"]
        assert "time=09:30" in prop_full["booking_url"]

        assert (await propose_appointment_booking(db, doctor_id=999999))["status"] == "not_found"

        monkeypatch.setattr(settings, "FEATURE_PROPOSE_BOOKING", False)
        assert (await propose_appointment_booking(db, doctor_id=first_doc.id))["status"] == "disabled"


async def test_tool_registry_executes_all_tools_and_error_handlers(monkeypatch):
    async with AsyncSessionLocal() as db:
        john = (
            await db.execute(select(User).where(User.email == "john.doe@example.com"))
        ).scalars().first()
        first_doc = (await db.execute(select(Doctor))).scalars().first()
        assert john is not None and first_doc is not None

        assert (await registry.execute_tool("search_doctors", {"specialty": "Cardi"}, db, john))["status"] in {"success", "not_found"}
        assert (await registry.execute_tool("get_doctor_profile", {"doctor_id": first_doc.id}, db, john))["status"] == "success"
        assert (await registry.execute_tool("get_doctor_availability", {"doctor_id": first_doc.id, "date_str": "2026-12-30"}, db, john))["status"] == "success"
        assert (await registry.execute_tool("list_services", {"department": "Cardi"}, db, john))["status"] == "success"
        assert (await registry.execute_tool("get_my_appointments", {}, db, john))["status"] == "success"
        assert (await registry.execute_tool("lookup_medicine", {"name": "Amoxicillin"}, db, john))["status"] == "found_internal"
        assert (await registry.execute_tool("handoff_to_triage", {"symptom_text": "mild sore throat"}, db, john))["status"] == "triage_assessed"
        assert (await registry.execute_tool("propose_appointment_booking", {"doctor_id": first_doc.id}, db, john))["status"] == "proposal"

        unknown = await registry.execute_tool("nonexistent_tool", {}, db, john)
        assert unknown["status"] == "error"
        assert "Unknown tool" in unknown["message"]

        # Validation error -> generic Exception handler
        bad_args = await registry.execute_tool("get_doctor_profile", {}, db, john)
        assert bad_args["status"] == "error"
        assert "Could not complete" in bad_args["message"]

        # TimeoutError handler
        async def _slow_list_services(db, department=None):
            await asyncio.sleep(0.2)
            return {"status": "success"}

        monkeypatch.setattr(registry, "list_services", _slow_list_services)
        timed_out = await registry.execute_tool(
            "list_services", {"department": "Cardi"}, db, john, timeout_seconds=0.01
        )
        assert timed_out["status"] == "error"
        assert "timed out" in timed_out["message"]


async def test_personalization_memory_api_error_and_update_paths():
    async with _async_client() as client:
        john_tok = (await _login(client, "john.doe@example.com"))["access_token"]
        headers = {"Authorization": f"Bearer {john_tok}"}

        # Unauthenticated checks
        assert (await client.get("/api/memory/any_key")).status_code == 401
        assert (await client.post("/api/memory/", json={"key": "k", "value": "v"})).status_code == 401
        assert (await client.delete("/api/memory/any_key")).status_code == 401

        # Missing key body / missing record
        assert (await client.post("/api/memory/", headers=headers, json={"value": "v"})).status_code == 400
        assert (await client.get("/api/memory/does_not_exist_xyz", headers=headers)).status_code == 404
        assert (await client.delete("/api/memory/does_not_exist_xyz", headers=headers)).status_code == 404

        # Create then update existing key, read, then delete
        key = f"pref_{uuid.uuid4().hex[:8]}"
        assert (await client.post("/api/memory/", headers=headers, json={"key": key, "value": "first"})).status_code == 201
        assert (await client.post("/api/memory/", headers=headers, json={"key": key, "value": "updated"})).status_code == 201
        got = await client.get(f"/api/memory/{key}", headers=headers)
        assert got.status_code == 200
        assert got.json() == "updated"
        assert (await client.delete(f"/api/memory/{key}", headers=headers)).status_code == 200


async def test_history_memory_sessions_summarization_and_cleanup(monkeypatch):
    async with AsyncSessionLocal() as db:
        john = (
            await db.execute(select(User).where(User.email == "john.doe@example.com"))
        ).scalars().first()
        jane = (
            await db.execute(select(User).where(User.email == "jane.smith@example.com"))
        ).scalars().first()
        assert john is not None and jane is not None

        # Create session and test ownership
        sess = await history_mod.get_or_create_session(db, user=john, title="History Unit Test")
        assert (await history_mod.get_accessible_session(db, sess.id, john)) is not None
        assert (await history_mod.get_accessible_session(db, sess.id, jane)) is None
        assert (await history_mod.get_or_create_session(db, session_id=sess.id, user=john)).id == sess.id

        with pytest.raises(history_mod.SessionAccessError):
            await history_mod.get_or_create_session(db, session_id=sess.id, user=jane)

        # Empty context initially
        assert await history_mod.get_sliding_window_context(db, sess.id) == []

        # Save short messages -> below window_size
        await history_mod.save_message(db, sess.id, "user", "Hello")
        await history_mod.save_message(db, sess.id, "assistant", "Hi there")
        short_ctx = await history_mod.get_sliding_window_context(db, sess.id, window_size=8)
        assert len(short_ctx) == 2

        # Save enough turns to exceed window_size=2 and test both LLM summary and fallback
        await history_mod.save_message(db, sess.id, "user", "I had a fever yesterday.")
        await history_mod.save_message(db, sess.id, "system", "Context note.")
        await history_mod.save_message(db, sess.id, "assistant", "Please hydrate well.")

        async def _fake_summary(**_kwargs):
            return "User reported fever yesterday; advised hydration."

        monkeypatch.setattr(history_mod, "generate_completion", _fake_summary)
        long_ctx = await history_mod.get_sliding_window_context(db, sess.id, window_size=2)
        assert long_ctx[0]["role"] == "system"
        assert "Earlier conversation summary" in long_ctx[0]["content"]
        assert len(long_ctx) == 3

        # Fallback path when LLM raises
        async def _failing_summary(**_kwargs):
            raise RuntimeError("LLM unavailable")

        monkeypatch.setattr(history_mod, "generate_completion", _failing_summary)
        fallback_ctx = await history_mod.get_sliding_window_context(db, sess.id, window_size=2)
        assert "Earlier conversation excerpts" in fallback_ctx[0]["content"]

        # Edge cases on _summarize_older_turns directly
        assert await history_mod._summarize_older_turns([]) == ""
        blank_turn = ChatMessage(session_id=sess.id, role="user", content="   ")
        assert await history_mod._summarize_older_turns([blank_turn]) == ""

        # Unauthorized clear returns False; authorized clear returns True
        assert await history_mod.clear_session_history(db, sess.id, user=jane) is False
        assert await history_mod.clear_session_history(db, sess.id, user=john) is True


async def test_chatbot_router_error_branches_sessions_feedback_and_ingest(monkeypatch):
    async with _async_client() as client:
        john_tok = (await _login(client, "john.doe@example.com"))["access_token"]
        john_headers = {"Authorization": f"Bearer {john_tok}"}

        # 1. check_rate_limit hits limit
        chatbot_router_mod._rate_limits.clear()
        assert chatbot_router_mod.check_rate_limit("k1", max_requests=1, window_seconds=60) is True
        assert chatbot_router_mod.check_rate_limit("k1", max_requests=1, window_seconds=60) is False

        # 2. 429 on /message and /stream when rate-limited
        monkeypatch.setattr(settings, "ENVIRONMENT", "development")
        monkeypatch.setattr(chatbot_router_mod, "check_rate_limit", lambda *_a, **_kw: False)
        assert (await client.post("/api/chatbot/message", json={"message": "hi"})).status_code == 429
        assert (await client.post("/api/chatbot/stream", json={"message": "hi"})).status_code == 429

        # Restore rate limiter
        monkeypatch.setattr(chatbot_router_mod, "check_rate_limit", lambda *_a, **_kw: True)

        # 3. 404 SessionAccessError on /message and /stream
        assert (
            (
                await client.post(
                    "/api/chatbot/message",
                    json={"message": "hi", "session_id": "nonexistent-session-uuid"},
                )
            ).status_code
            == 404
        )
        assert (
            (
                await client.post(
                    "/api/chatbot/stream",
                    json={"message": "hi", "session_id": "nonexistent-session-uuid"},
                )
            ).status_code
            == 404
        )

        # 4. Workflow failure fallback on /message and /stream
        async def _broken_workflow(**_kwargs):
            raise RuntimeError("workflow boom")

        monkeypatch.setattr(chatbot_router_mod, "run_chatbot_workflow", _broken_workflow)
        fb_msg = await client.post("/api/chatbot/message", headers=john_headers, json={"message": "help"})
        assert fb_msg.status_code == 200
        assert fb_msg.json()["route"] == "fallback"
        sess_id = fb_msg.json()["session_id"]
        msg_id = fb_msg.json()["message_id"]

        async with client.stream(
            "POST",
            "/api/chatbot/stream",
            headers=john_headers,
            json={"message": "stream help", "session_id": sess_id},
        ) as stream_resp:
            assert stream_resp.status_code == 200
            chunks = [chunk async for chunk in stream_resp.aiter_text()]
            assert '"route": "fallback"' in "".join(chunks)

        # 5. Citations serialization on /message
        async def _cited_workflow(**_kwargs):
            return {
                "final_answer": "Clinic opens at 8 AM.",
                "info_badge": "verified",
                "citations": [{"title": "FAQ", "section": "Hours"}],
                "routes": ["general_rag"],
                "suggested_actions": [],
                "is_emergency": False,
            }

        monkeypatch.setattr(chatbot_router_mod, "run_chatbot_workflow", _cited_workflow)
        cited = await client.post(
            "/api/chatbot/message",
            headers=john_headers,
            json={"message": "hours?", "session_id": sess_id},
        )
        assert cited.status_code == 200
        assert len(cited.json()["citations"]) == 1

        # 6. Create explicit session, rename (200 & 404), get messages (404, valid + malformed JSON citations)
        explicit_sess = await client.post("/api/chatbot/sessions", headers=john_headers, json={"title": "Manual Session"})
        assert explicit_sess.status_code == 200
        explicit_id = explicit_sess.json()["id"]
        assert (await client.delete(f"/api/chatbot/sessions/{explicit_id}", headers=john_headers)).status_code == 200

        assert (
            (
                await client.patch(
                    "/api/chatbot/sessions/nonexistent-id",
                    headers=john_headers,
                    json="New Title",
                )
            ).status_code
            == 404
        )
        renamed = await client.patch(
            f"/api/chatbot/sessions/{sess_id}",
            headers=john_headers,
            json="Updated Title",
        )
        assert renamed.status_code == 200
        assert renamed.json()["title"] == "Updated Title"

        assert (
            (
                await client.get("/api/chatbot/sessions/nonexistent-id/messages", headers=john_headers)
            ).status_code
            == 404
        )

        # Inject a malformed citations row into sess_id to exercise try/except in get_messages
        async with AsyncSessionLocal() as db:
            bad_cit_msg = ChatMessage(
                session_id=sess_id,
                role="assistant",
                content="Corrupted citations test",
                info_badge="general",
                citations="{not-valid-json",
                metadata_json="{}",
            )
            db.add(bad_cit_msg)
            await db.commit()

        msgs = await client.get(f"/api/chatbot/sessions/{sess_id}/messages", headers=john_headers)
        assert msgs.status_code == 200
        assert any(len(m["citations"]) == 1 for m in msgs.json())
        assert any(
            m["content"] == "Corrupted citations test" and m["citations"] == []
            for m in msgs.json()
        )

        # 7. Feedback endpoint
        fb = await client.post(
            "/api/chatbot/feedback",
            headers=john_headers,
            json={"message_id": msg_id, "rating": "thumbs_up", "comment": "Helpful"},
        )
        assert fb.status_code == 201

        # 8. Delete session (404 then 200)
        assert (
            (await client.delete("/api/chatbot/sessions/nonexistent-id", headers=john_headers)).status_code
            == 404
        )
        assert (
            (await client.delete(f"/api/chatbot/sessions/{sess_id}", headers=john_headers)).status_code
            == 200
        )

        # 9. Admin ingest (403 for patient, 200 for admin)
        assert (
            (await client.post("/api/chatbot/admin/ingest", headers=john_headers, json={})).status_code
            == 403
        )

        admin_email = f"chadmin_{uuid.uuid4().hex[:8]}@example.com"
        async with AsyncSessionLocal() as db:
            admin = User(
                email=admin_email,
                full_name="Chat Admin",
                hashed_password=hash_password("adminpw"),
                role=UserRole.ADMIN,
                is_active=True,
            )
            db.add(admin)
            await db.commit()
            await db.refresh(admin)

        try:
            admin_tok = (await _login(client, admin_email, "adminpw"))["access_token"]

            async def _fake_ingest(_dir, _db, reindex=False):
                return {
                    "status": "completed",
                    "documents_ingested": 2,
                    "total_chunks": 5,
                    "message": "Ingested",
                }

            monkeypatch.setattr(chatbot_router_mod, "ingest_directory", _fake_ingest)
            ing = await client.post(
                "/api/chatbot/admin/ingest",
                headers={"Authorization": f"Bearer {admin_tok}"},
                json={"directory_path": "./knowledge_base", "reindex": True},
            )
            assert ing.status_code == 200
            assert ing.json()["total_chunks"] == 5
        finally:
            async with AsyncSessionLocal() as db:
                await db.execute(delete(User).where(User.id == admin.id))
                await db.commit()

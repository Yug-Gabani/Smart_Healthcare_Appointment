import io
import json
import time
from types import SimpleNamespace
import urllib.request

import pytest

from backend.app.chatbot.memory import history as hist_mod
from backend.app.chatbot.sources.contracts import SourceRequest
from backend.app.chatbot.sources.csv_source import CsvKnowledgeSource, CsvSchemaError
from backend.app.chatbot.sources.markdown_source import MarkdownKnowledgeSource
from backend.app.chatbot.sources.postgres_source import PostgresToolKnowledgeSource
from backend.app.chatbot.tools import appointment_tools as appt_tools
from backend.app.chatbot.tools import doctor_tools as doc_tools
from backend.app.chatbot.tools import medicine_tools as med_tools
from backend.app.core.config import settings
from backend.app.core.database import AsyncSessionLocal
from backend.app.models.chatbot import ChatMessage, ChatSession
from backend.app.models.user import User


# =====================================================================
# Knowledge Sources: postgres_source, markdown_source, csv_source
# =====================================================================


@pytest.mark.asyncio
async def test_postgres_markdown_and_csv_sources(tmp_path):
    pg = PostgresToolKnowledgeSource()
    assert await pg.retrieve(SourceRequest(query="hello", routes=["website_help"], db=None)) == []

    async with AsyncSessionLocal() as db:
        # Fee query without doctor_name must return [] (anti-hallucination guard)
        no_doc = await pg.retrieve(SourceRequest(
            query="What is the doctor consultation fee?", routes=["doctor_service_lookup"], db=db, entities={}
        ))
        assert no_doc == []

        # Doctor + service lookup
        doc_hits = await pg.retrieve(SourceRequest(
            query="Find cardiologist Dr. Sarah Smith",
            routes=["doctor_service_lookup"],
            db=db,
            entities={"doctor_name": "Sarah Smith", "specialty": "Cardiology"},
        ))
        assert len(doc_hits) == 1
        assert doc_hits[0].record_id.startswith("doctor:")
        assert "Cardiology" in doc_hits[0].content
        assert doc_hits[0].metadata["evidence_kind"] == "structured_record"

        svc_hits = await pg.retrieve(SourceRequest(
            query="What cardiology services and EEG screenings are available?",
            routes=["doctor_service_lookup"],
            db=db,
            entities={},
        ))
        assert all(r.metadata["record_type"] == "service" for r in svc_hits)

    # MarkdownKnowledgeSource validation & ranking
    with pytest.raises(ValueError, match="application or medical"):
        MarkdownKnowledgeSource("bad", "other", [])

    doc_file = tmp_path / "app_guide.md"
    doc_file.write_text(
        "# App Guide\n\nIntro\n\n## Staff Rules\ndoctor doctor note\n\n"
        "## Finding Care\nUse the Doctors page to locate a specialist easily.\n",
        encoding="utf-8",
    )
    app_src = MarkdownKnowledgeSource("app-md", "application", [str(doc_file), str(tmp_path / "missing.md")], top_k=5)
    assert await app_src.retrieve(SourceRequest(query="find doctor", routes=["health_general"])) == []
    app_res = await app_src.retrieve(SourceRequest(query="find a doctor", routes=["website_help"]))
    # application category limits to top 1 and boosts "Doctors page" over repeated "doctor"
    assert len(app_res) == 1
    assert app_res[0].section == "Finding Care"
    assert app_res[0].trust_level == "official"

    med_file = tmp_path / "med.md"
    med_file.write_text("# Med\n\n## BP\nBlood pressure hypertension diabetes abcde mole guide.", encoding="utf-8")
    med_src = MarkdownKnowledgeSource("med-md", "medical", [str(med_file)], top_k=3)
    med_res = await med_src.retrieve(SourceRequest(query="bp diabetic mole", routes=["health_general"]))
    assert len(med_res) == 1
    assert med_res[0].trust_level == "verified_clinical"

    # CsvKnowledgeSource validation + retrieve
    with pytest.raises(ValueError, match="source_id"):
        CsvKnowledgeSource.from_config({"source_id": "  ", "path": "x.csv", "field_mapping": {"doctor_name": "name"}})
    with pytest.raises(ValueError, match="path"):
        CsvKnowledgeSource.from_config({"source_id": "s1", "path": "", "field_mapping": {"doctor_name": "name"}})
    with pytest.raises(ValueError, match="field_mapping"):
        CsvKnowledgeSource.from_config({"source_id": "s1", "path": "x.csv", "field_mapping": {}})
    with pytest.raises(ValueError, match="patient or credential"):
        CsvKnowledgeSource.from_config({"source_id": "s1", "path": "x.csv", "field_mapping": {"patient_email": "e"}})
    with pytest.raises(ValueError, match="public doctor/service"):
        CsvKnowledgeSource.from_config({"source_id": "s1", "path": "x.csv", "field_mapping": {"doctor_name": "n"}, "category": "personal"})

    csv_path = tmp_path / "docs.csv"
    csv_path.write_text("doctor,spec,fee\nDr. Aria,Neurology,$180\nDr. Rao,Cardiology,$140\n", encoding="utf-8")
    csv_src = CsvKnowledgeSource.from_config({
        "source_id": "csv-docs",
        "path": str(csv_path),
        "field_mapping": {"doctor_name": "doctor", "specialty": "spec", "fee": "fee"},
    })
    assert await csv_src.retrieve(SourceRequest(query="Aria fee", routes=["website_help"])) == []
    assert await csv_src.retrieve(SourceRequest(query="doctor fee", routes=["doctor_service_lookup"], entities={})) == []
    csv_hits = await csv_src.retrieve(SourceRequest(
        query="Aria consultation fee", routes=["doctor_service_lookup"], entities={"doctor_name": "Aria"}
    ))
    assert len(csv_hits) == 1
    assert "Doctor Name: Dr. Aria" in csv_hits[0].content

    bad_csv = tmp_path / "bad_headers.csv"
    bad_csv.write_text("other,col\n1,2\n", encoding="utf-8")
    bad_src = CsvKnowledgeSource("csv-bad", str(bad_csv), {"doctor_name": "doctor"})
    with pytest.raises(CsvSchemaError, match="does not match"):
        await bad_src.retrieve(SourceRequest(query="test", routes=["doctor_service_lookup"]))


# =====================================================================
# Tools: medicine_tools, doctor_tools, appointment_tools
# =====================================================================


@pytest.mark.asyncio
async def test_medicine_doctor_and_appointment_tools(monkeypatch):
    med_tools._medicine_cache.clear()
    async with AsyncSessionLocal() as db:
        # Internal DB hit vs not_found with OpenFDA disabled
        monkeypatch.setattr(settings, "FEATURE_EXTERNAL_MEDICINE_API", False)
        not_found = await med_tools.lookup_medicine(db, "UnicornPillXYZ")
        assert not_found["status"] == "not_found"
        assert "UnicornPillXYZ" in not_found["message"]

        # Cache hit vs expired TTL boundary
        med_tools._medicine_cache["cachedmed"] = {"data": {"status": "found_external", "source": "Cache"}, "timestamp": time.time()}
        assert (await med_tools.lookup_medicine(db, "CachedMed"))["source"] == "Cache"

        med_tools._medicine_cache["expiredmed"] = {
            "data": {"status": "found_external", "source": "OldCache"},
            "timestamp": time.time() - (med_tools.CACHE_TTL_SECONDS + 10),
        }
        monkeypatch.setattr(settings, "FEATURE_EXTERNAL_MEDICINE_API", True)

        class FakeHTTPResp:
            status = 200

            def read(self):
                return json.dumps({
                    "results": [{
                        "indications_and_usage": ["Relief of pain"],
                        "warnings": ["Caution in liver disease"],
                        "adverse_reactions": ["Mild nausea"],
                    }]
                }).encode("utf-8")

            def __enter__(self):
                return self

            def __exit__(self, *_a):
                return False

        monkeypatch.setattr(urllib.request, "urlopen", lambda *_a, **_kw: FakeHTTPResp())
        fda = await med_tools.lookup_medicine(db, "expiredmed")
        assert fda["status"] == "found_external"
        assert fda["source"] == "US FDA Drug Information Directory"
        assert fda["indications"] == "Relief of pain"

        # Doctor tools: prefix stripping + profile/availability missing & found
        found_sarah = await doc_tools.search_doctors(db, name="Dr. Sarah Smith", day_of_week="Monday")
        assert found_sarah["status"] == "success"
        assert found_sarah["doctors"][0]["name"] == "Sarah Smith"

        no_doc = await doc_tools.search_doctors(db, specialty="Oncology", name="Nobody")
        assert no_doc["status"] == "not_found"
        assert no_doc["doctors"] == []

        doc_id = found_sarah["doctors"][0]["doctor_id"]
        prof = await doc_tools.get_doctor_profile(db, doc_id)
        assert prof["status"] == "success"
        assert prof["specialty"] == "Cardiology"
        assert (await doc_tools.get_doctor_profile(db, 999999))["status"] == "not_found"

        avail = await doc_tools.get_doctor_availability(db, doc_id, date_str="2099-01-01")
        assert avail["status"] == "success"
        assert avail["date_queried"] == "2099-01-01"
        assert (await doc_tools.get_doctor_availability(db, 999999))["status"] == "not_found"

        # Appointment tools
        unauth = await appt_tools.get_my_appointments(db, None)
        assert unauth["status"] == "unauthorized"

        from sqlalchemy.future import select
        john = (await db.execute(select(User).where(User.email == "john.doe@example.com"))).scalars().first()
        appts_res = await appt_tools.get_my_appointments(db, john)
        assert appts_res["status"] == "success"
        assert appts_res["patient_name"] == "John Doe"

        monkeypatch.setattr(settings, "FEATURE_PROPOSE_BOOKING", False)
        assert (await appt_tools.propose_appointment_booking(db, doc_id))["status"] == "disabled"

        monkeypatch.setattr(settings, "FEATURE_PROPOSE_BOOKING", True)
        assert (await appt_tools.propose_appointment_booking(db, 999999))["status"] == "not_found"
        prop = await appt_tools.propose_appointment_booking(db, doc_id, preferred_date="2026-12-20", preferred_time="11:00")
        assert prop["status"] == "proposal"
        assert prop["booking_url"] == f"/portal/appointments/book?doctorId={doc_id}&date=2026-12-20&time=11:00"
        assert prop["requires_confirmation"] is True


# =====================================================================
# Memory / History: history.py
# =====================================================================


@pytest.mark.asyncio
async def test_memory_history_lifecycle_access_and_summarization(monkeypatch):
    assert hist_mod._session_matches_principal(SimpleNamespace(user_id=None), None) is True
    assert hist_mod._session_matches_principal(SimpleNamespace(user_id=1), None) is False
    assert hist_mod._session_matches_principal(SimpleNamespace(user_id=5), SimpleNamespace(id=5)) is True
    assert hist_mod._session_matches_principal(SimpleNamespace(user_id=5), SimpleNamespace(id=6)) is False

    # _summarize_older_turns empty / success / fallback
    assert await hist_mod._summarize_older_turns([]) == ""
    turns = [
        SimpleNamespace(role="user", content="I have fever"),
        SimpleNamespace(role="assistant", content="Rest and hydrate"),
        SimpleNamespace(role="system", content="Note"),
    ]

    async def ok_sum(*_a, **_kw):
        return "User reported fever."

    monkeypatch.setattr(hist_mod, "generate_completion", ok_sum)
    s_ok = await hist_mod._summarize_older_turns(turns)
    assert s_ok.startswith("[Earlier conversation summary.")
    assert "User reported fever." in s_ok

    async def bad_sum(*_a, **_kw):
        raise RuntimeError("llm down")

    monkeypatch.setattr(hist_mod, "generate_completion", bad_sum)
    s_fb = await hist_mod._summarize_older_turns(turns)
    assert s_fb.startswith("[Earlier conversation excerpts.")
    assert "User: I have fever" in s_fb
    assert "Other: Note" in s_fb

    # Full DB session create -> save -> window -> ownership check -> clear
    async with AsyncSessionLocal() as db:
        from sqlalchemy.future import select
        john = (await db.execute(select(User).where(User.email == "john.doe@example.com"))).scalars().first()
        jane = (await db.execute(select(User).where(User.email == "jane.smith@example.com"))).scalars().first()

        sess = await hist_mod.get_or_create_session(db, user=john, title="Hardening Chat")
        with pytest.raises(hist_mod.SessionAccessError):
            await hist_mod.get_or_create_session(db, session_id=sess.id, user=jane)

        assert await hist_mod.clear_session_history(db, sess.id, user=jane) is False

        for idx in range(5):
            await hist_mod.save_message(db, sess.id, "user" if idx % 2 == 0 else "assistant", f"Turn {idx}")

        ctx_short = await hist_mod.get_sliding_window_context(db, sess.id, window_size=5)
        assert len(ctx_short) == 5
        assert ctx_short[0]["content"] == "Turn 0"

        ctx_windowed = await hist_mod.get_sliding_window_context(db, sess.id, window_size=2)
        assert len(ctx_windowed) == 3
        assert ctx_windowed[0]["role"] == "system"
        assert ctx_windowed[1]["content"] == "Turn 3"
        assert ctx_windowed[2]["content"] == "Turn 4"

        assert await hist_mod.clear_session_history(db, sess.id, user=john) is True
        assert await hist_mod.get_session_history(db, sess.id) == []


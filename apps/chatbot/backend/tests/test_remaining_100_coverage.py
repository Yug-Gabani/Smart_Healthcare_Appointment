from pathlib import Path
from types import SimpleNamespace

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from backend.app.chatbot.graph import llm as llm_mod
from backend.app.chatbot.graph.nodes import answer_generator, query_understanding, router as router_node_mod
from backend.app.chatbot.memory import history as history_mod
from backend.app.chatbot.rag import ingestion as ingestion_mod
from backend.app.chatbot.sources.contracts import SourceRequest
from backend.app.chatbot.sources.csv_source import CsvKnowledgeSource
from backend.app.core import database
from backend.app.core.config import settings


def test_llm_safe_diagnostic_exception_and_mock_followup():
    class ExplodingError(Exception):
        @property
        def code(self):
            raise RuntimeError("no code")

        @property
        def response(self):
            raise RuntimeError("no response")

        @property
        def status(self):
            raise RuntimeError("no status")

    assert llm_mod._safe_provider_diagnostic(ExplodingError("x")) == ""

    raw = llm_mod._generate_mock_completion(
        '{"message": "what about it and aur "}',
        system_prompt="Classify the latest message",
    )
    assert '"follow_up"' in raw


async def test_graph_node_edge_lines(monkeypatch):
    # answer_generator line 87: blank user history turn
    state = {
        "user_query": "Any advice?",
        "history": [{"role": "user", "content": "   "}],
        "evidence": [],
        "citations": [],
        "routes": ["health_general"],
    }
    monkeypatch.setattr(answer_generator, "generate_completion", lambda *a, **kw: _async_val("Drink water."))
    res = await answer_generator.answer_generator_node(state)
    assert "Drink water" in res["draft_answer"]

    # query_understanding lines 84 & 106
    assert query_understanding._doctor_name_from_history([{"role": "user", "content": "Ask Dr. Sarah Smith"}]) == "Sarah Smith"
    assert query_understanding._doctor_name_from_history([{"role": "user", "content": "Hello"}]) is None

    # router line 172: follow_up-only intent with empty fallback resolves to out_of_scope
    monkeypatch.setattr(router_node_mod, "generate_completion", lambda *a, **kw: _async_val('{"intents": ["follow_up"]}'))
    monkeypatch.setattr(router_node_mod, "_conservative_fallback", lambda *a, **kw: [])
    r_out = await router_node_mod.router_node({"user_query": "random topic", "history": []})
    assert r_out["routes"] == ["out_of_scope"]


async def _async_val(val):
    return val


async def test_history_other_role_ingestion_blank_section_and_csv_relative(tmp_path, monkeypatch):
    # history.py line 331: role != user/assistant -> "Other"
    async def boom(*_a, **_kw):
        raise RuntimeError("fail")

    monkeypatch.setattr(history_mod, "generate_completion", boom)
    summary = await history_mod._summarize_older_turns([SimpleNamespace(role="system", content="Context note")])
    assert "Other: Context note" in summary

    # ingestion.py line 70: leading newline before ## produces blank leading section
    md_file = tmp_path / "policy_doc.md"
    md_file.write_text("\n## Policies\nCancellation policy details.", encoding="utf-8")
    chunks = ingestion_mod.parse_markdown_document(str(md_file))
    assert len(chunks) == 1

    # csv_source.py line 50: relative path resolution against missing optional file
    src = CsvKnowledgeSource(
        source_id="rel",
        title="Rel CSV",
        category="website_help",
        path="knowledge_base/nonexistent_optional.csv",
        field_mapping={"topic": "topic"},
    )
    records = await src.retrieve(SourceRequest(query="cancellation", routes=["website_help"], entities={}, limit=3))
    assert records == []


async def test_database_init_migrates_missing_user_id_column(tmp_path, monkeypatch):
    db_file = tmp_path / "legacy.db"
    test_engine = create_async_engine(f"sqlite+aiosqlite:///{db_file}")
    async with test_engine.begin() as conn:
        await conn.execute(text("CREATE TABLE knowledge_document_chunks (id INTEGER PRIMARY KEY, doc_id TEXT)"))

    monkeypatch.setattr(database, "engine", test_engine)
    monkeypatch.setattr(settings, "DATABASE_URL", f"sqlite+aiosqlite:///{db_file}")
    await database.init_db()

    async with test_engine.begin() as conn:
        cols = [row[1] for row in (await conn.execute(text("PRAGMA table_info(knowledge_document_chunks)"))).fetchall()]
    await test_engine.dispose()
    assert "user_id" in cols


async def test_remaining_branch_arcs_for_100_percent(tmp_path, monkeypatch):
    import importlib
    import os
    from httpx import AsyncClient, ASGITransport
    from backend.app.main import app
    from backend.app.chatbot.graph.nodes import safety_postprocessor, tool_executor_node
    from backend.app.chatbot.rag import embeddings as emb_mod
    from backend.app.models.chatbot import ChatMessage, ChatSession, KnowledgeDocumentChunk
    from backend.app.models.user import User, UserRole
    from backend.app.core.security import hash_password, create_access_token

    # 1. answer_generator.py: non-matching status / unknown tool branches (184->177, 216->177, 227->177, 254->177, 263->177, 264->177)
    monkeypatch.setattr(answer_generator, "generate_completion", lambda *a, **kw: _async_val("Fallback answer."))
    ag_out = await answer_generator.answer_generator_node({
        "user_query": "Check tools",
        "history": [],
        "evidence": [],
        "citations": [],
        "routes": ["health_general"],
        "tool_results": [
            {"tool": "get_my_appointments", "result": {"status": "error"}},
            {"tool": "get_doctor_profile", "result": {"status": "not_found"}},
            {"tool": "list_services", "result": {"status": "error"}},
            {"tool": "handoff_to_triage", "result": {"status": "error"}},
            {"tool": "propose_appointment_booking", "result": {"status": "error"}},
            {"tool": "unknown_tool", "result": {}},
        ],
    })
    assert "Fallback answer" in ag_out["draft_answer"]

    # 2. query_understanding.py: 34->40, 49->54, 103->74, 176->180, 187->190
    assert query_understanding._doctor_name_from_query("Dr. Cardiology consultation") is None
    assert query_understanding._doctor_name_from_query("My appointment fees") is None
    assert query_understanding._doctor_name_from_history([
        {"role": "assistant", "content": "Physician Profile: 123"},
        {"role": "user", "content": "Hello"},
    ]) is None
    qu_followup_no_doc = query_understanding.query_understanding_node({
        "user_query": "What are his fees?",
        "history": [{"role": "assistant", "content": "PulseCare verified specialists are listed."}],
    })
    assert "doctor_name" not in qu_followup_no_doc["extracted_entities"]
    qu_bare_non_name = query_understanding.query_understanding_node({
        "user_query": "Doctor fee",
        "history": [{"role": "assistant", "content": "PulseCare verified specialists are listed."}],
    })
    assert "doctor_name" not in qu_bare_non_name["extracted_entities"]

    # 3. safety_postprocessor.py: 82->56 (tool not in cited list)
    sp_out = safety_postprocessor.safety_postprocessor_node({
        "draft_answer": "Here is your info.",
        "routes": ["personal_data"],
        "retrieved_docs": [],
        "tool_results": [{"tool": "get_my_appointments", "result": {"status": "success"}}],
        "generation_failed": False,
    })
    assert sp_out["citations"] == []

    # 4. tool_executor_node.py: 42->46, 46->53 (medicine_info route with no candidate word)
    te_out = await tool_executor_node.tool_executor_node(
        {
            "routes": ["medicine_info"],
            "extracted_entities": {},
            "sanitized_query": "about what medicine does take side effects",
            "user_id": None,
        },
        db=None,
        current_user=None,
    )
    assert te_out["tool_results"] == []

    # 5. history.py: 276->279 (save_message with missing session), 381->395 (empty LLM summary), 444->452 (blank older turns)
    async with database.AsyncSessionLocal() as db_session:
        msg_orphan = await history_mod.save_message(db_session, session_id="nonexistent-session-id", role="user", content="Hi")
        assert msg_orphan.session_id == "nonexistent-session-id"

        monkeypatch.setattr(history_mod, "generate_completion", lambda *a, **kw: _async_val("   "))
        empty_sum_fallback = await history_mod._summarize_older_turns([SimpleNamespace(role="user", content="Fever")])
        assert "Earlier conversation excerpts" in empty_sum_fallback

        import uuid
        uid_suffix = uuid.uuid4().hex[:8]
        sess_blank_id = f"sess-blank-{uid_suffix}"
        sess_blank = ChatSession(id=sess_blank_id, title="Blank")
        db_session.add(sess_blank)
        await db_session.commit()
        await history_mod.save_message(db_session, session_id=sess_blank_id, role="user", content="   ")
        await history_mod.save_message(db_session, session_id=sess_blank_id, role="user", content="Actual question")
        ctx_blank = await history_mod.get_sliding_window_context(db_session, session_id=sess_blank_id, window_size=1)
        assert len(ctx_blank) == 1
        assert ctx_blank[0]["content"] == "Actual question"

        # 6. embeddings.py: 33->35 (norm == 0), 48->51 (_local_model already loaded)
        with monkeypatch.context() as mp:
            mp.setattr(emb_mod.math, "sqrt", lambda _x: 0.0)
            assert emb_mod._get_mock_embedding("hello", dim=8) != []
        class FakeModel:
            def encode(self, text, normalize_embeddings=True):
                return SimpleNamespace(tolist=lambda: [0.1, 0.2])
        monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "huggingface")
        monkeypatch.setattr(emb_mod, "_local_model", FakeModel())
        assert emb_mod.get_embedding("hello") == [0.1, 0.2]

        # 7. chatbot/router.py: 311->316 (message with empty citations)
        sess_msg_id = f"sess-no-cits-{uid_suffix}"
        sess_msg = ChatSession(id=sess_msg_id, title="NoCits")
        db_session.add(sess_msg)
        await db_session.flush()
        db_session.add(ChatMessage(session_id=sess_msg_id, role="user", content="Hello", citations=""))
        await db_session.commit()

        # 8. documents.py: 136->143 (delete document when user_dir does not exist on disk)
        u = User(email=f"nodir-{uid_suffix}@test.com", full_name="No Dir", hashed_password=hash_password("Pass@1234"), role=UserRole.PATIENT)
        db_session.add(u)
        await db_session.commit()
        await db_session.refresh(u)
        doc_id = f"doc-missing-dir-{uid_suffix}"
        db_session.add(KnowledgeDocumentChunk(
            doc_id=doc_id,
            title="a.txt",
            section="S1",
            doc_type="pdf",
            chunk_index=0,
            content="hi",
            last_updated="2026-12-03",
            embedding_json="[]",
            user_id=u.id,
        ))
        await db_session.commit()
        user_dir = os.path.abspath(os.path.join(settings.DOCUMENTS_ROOT, str(u.id)))
        assert not os.path.isdir(user_dir)
        token = create_access_token(str(u.id), role=u.role.value)

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as async_client:
        msgs_resp = await async_client.get(f"/api/chatbot/sessions/{sess_msg_id}/messages")
        assert msgs_resp.status_code == 200
        assert msgs_resp.json()[0]["citations"] == []

        del_resp = await async_client.delete(f"/api/documents/{doc_id}", headers={"Authorization": f"Bearer {token}"})
        assert del_resp.status_code == 200

    # 9. core/database.py: 8->11 and 74->exit (non-sqlite DATABASE_URL)
    class DummyConn:
        async def run_sync(self, fn):
            return None
    class DummyCtx:
        async def __aenter__(self):
            return DummyConn()
        async def __aexit__(self, *a):
            return False
    class DummyEngine:
        def begin(self):
            return DummyCtx()

    orig_url = settings.DATABASE_URL
    orig_engine = database.engine
    orig_session_local = database.AsyncSessionLocal
    try:
        monkeypatch.setattr(settings, "DATABASE_URL", "postgresql+asyncpg://user:pass@localhost:5432/db")
        import sqlalchemy.ext.asyncio as sa_async
        monkeypatch.setattr(sa_async, "create_async_engine", lambda *a, **kw: DummyEngine())
        importlib.reload(database)
        await database.init_db()
    finally:
        monkeypatch.setattr(settings, "DATABASE_URL", orig_url)
        importlib.reload(database)
        database.engine = orig_engine
        database.AsyncSessionLocal = orig_session_local
        database.async_sessionmaker = orig_session_local

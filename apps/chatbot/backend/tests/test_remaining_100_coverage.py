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

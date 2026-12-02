import asyncio
import json
import sys
import types
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest

from backend.app.chatbot.graph import llm as llm_mod
from backend.app.chatbot.rag import embeddings as emb_mod
from backend.app.chatbot.rag import ingestion as ing_mod
from backend.app.chatbot.rag import query_transform as qt_mod
from backend.app.chatbot.rag import retriever as ret_mod
from backend.app.chatbot.sources import csv_source as csv_source_mod
from backend.app.chatbot.sources.contracts import EvidenceRecord, SourceRequest
from backend.app.chatbot.sources.csv_source import CsvKnowledgeSource, CsvSchemaError
from backend.app.chatbot.sources.markdown_source import MarkdownKnowledgeSource
from backend.app.chatbot.sources.matching import is_doctor_specific_fee_request
from backend.app.chatbot.sources.postgres_source import PostgresToolKnowledgeSource
from backend.app.chatbot.sources.registry import SourceRegistry, build_source_registry
from backend.app.core.config import settings
from backend.app.core.database import AsyncSessionLocal


def test_embeddings_providers_batch_and_cosine(monkeypatch):
    # Empty string -> zero vector
    assert all(v == 0.0 for v in emb_mod._get_mock_embedding("", dim=16))

    # Cosine edge cases
    assert emb_mod.cosine_similarity([], []) == 0.0
    assert emb_mod.cosine_similarity([1.0, 0.0], [1.0]) == 0.0
    assert emb_mod.cosine_similarity([1.0, 0.0], [0.5, 0.5]) == 0.5

    # HuggingFace / SentenceTransformer branch
    class _FakeVec:
        def __init__(self, vals):
            self._vals = vals

        def tolist(self):
            return self._vals

    class _FakeST:
        def __init__(self, _model):
            pass

        def encode(self, _text, normalize_embeddings=True):
            return _FakeVec([0.1, 0.2, 0.3])

    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        types.SimpleNamespace(SentenceTransformer=_FakeST),
    )
    monkeypatch.setattr(emb_mod, "_local_model", None)
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "huggingface")
    assert emb_mod.get_embedding("hello") == [0.1, 0.2, 0.3]

    # Gemini provider success & fallback exception
    class _FakeGenAIClient:
        def __init__(self, api_key=None):
            self.models = SimpleNamespace(
                embed_content=lambda model, contents: SimpleNamespace(
                    embedding=SimpleNamespace(values=[0.9, 0.8])
                )
            )

    google_pkg = types.ModuleType("google")
    genai_mod = types.SimpleNamespace(Client=_FakeGenAIClient)
    google_pkg.genai = genai_mod
    monkeypatch.setitem(sys.modules, "google", google_pkg)
    monkeypatch.setitem(sys.modules, "google.genai", genai_mod)
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "gemini")
    monkeypatch.setattr(settings, "LLM_API_KEY", "test-key")
    assert emb_mod.get_embedding("hello") == [0.9, 0.8]

    class _FailingGenAIClient:
        def __init__(self, api_key=None):
            raise RuntimeError("embed failed")

    genai_mod.Client = _FailingGenAIClient
    fallback = emb_mod.get_embedding("fallback")
    assert len(fallback) == settings.EMBEDDING_DIMENSION

    # Unknown provider fallback & batch helper
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "unknown-provider")
    batch = emb_mod.get_embeddings_batch(["one", "two"])
    assert len(batch) == 2


def test_query_transform_rewrite_and_expand():
    assert qt_mod.rewrite_query_with_history("  plain query  ", []) == "plain query"
    assert (
        qt_mod.rewrite_query_with_history(
            "What are clinic hours?", [{"role": "user", "content": "hi"}]
        )
        == "What are clinic hours?"
    )

    bold_doc_hist = [{"role": "assistant", "content": "**Elena Garcia** — Neurology specialist."}]
    rewritten_doc = qt_mod.rewrite_query_with_history("What is her consultation fee?", bold_doc_hist)
    assert "[regarding Dr. Elena Garcia]" in rewritten_doc

    med_hist = [{"role": "assistant", "content": "Amoxicillin is an antibiotic."}]
    assert "[regarding Amoxicillin]" in qt_mod.rewrite_query_with_history(
        "What is this medicine dosage?", med_hist
    )

    spec_hist = [{"role": "assistant", "content": "You can visit Cardiology clinic."}]
    assert "[department: Cardiology]" in qt_mod.rewrite_query_with_history(
        "When is their department open?", spec_hist
    )

    expanded = qt_mod.expand_queries(
        "book doctor cost cancel insurance triage symptom appointment"
    )
    assert len(expanded) == 7


async def test_retriever_rerank_and_auto_ingest_empty(monkeypatch):
    long_chunk = ret_mod.RetrievedChunk(
        chunk_id=1,
        doc_id="d1",
        title="Clinic Guide",
        section="Fees",
        content="A" * 220,
        doc_type="markdown",
        trust_level="official",
        source_url="/docs/guide.md",
        last_updated="2026-01-01",
        score=0.5,
        metadata={},
    )
    cit = long_chunk.to_citation()
    assert cit["snippet"].endswith("...")

    assert ret_mod._rerank_candidates("query", []) == []

    # Cross-encoder success
    class _FakeCrossEncoder:
        def __init__(self, _model):
            pass

        def predict(self, pairs):
            return [0.9 for _ in pairs]

    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        types.SimpleNamespace(CrossEncoder=_FakeCrossEncoder),
    )
    monkeypatch.setattr(ret_mod, "_cross_encoder_model", None)
    monkeypatch.setattr(settings, "RERANKER_PROVIDER", "cross-encoder")
    reranked = ret_mod._rerank_candidates("clinic guide", [long_chunk], top_k=1)
    assert reranked[0].score == 0.9

    # Cross-encoder exception -> fallback fine-grained ranker with bonuses
    class _BrokenCrossEncoder:
        def __init__(self, _model):
            raise RuntimeError("no model")

    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        types.SimpleNamespace(CrossEncoder=_BrokenCrossEncoder),
    )
    monkeypatch.setattr(ret_mod, "_cross_encoder_model", None)
    phrase_chunk = ret_mod.RetrievedChunk(
        chunk_id=2,
        doc_id="d2",
        title="Booking Guide",
        section="Schedule Policy",
        content="how to schedule appointment",
        doc_type="markdown",
        trust_level="official",
        source_url="/docs/booking.md",
        last_updated="2026-01-01",
        score=0.1,
        metadata={},
    )
    ranked_fallback = ret_mod._rerank_candidates("schedule appointment", [phrase_chunk], top_k=1)
    assert ranked_fallback[0].score > 0.1

    # hybrid_retrieve empty result triggers ingest_directory (mocked to keep DB clean)
    monkeypatch.setattr(settings, "RERANKER_PROVIDER", "mock")
    called = []

    async def _noop_ingest(_dir, _db, reindex=False):
        called.append((_dir, reindex))
        return {"status": "success", "documents_ingested": 0, "total_chunks": 0, "message": "ok"}

    monkeypatch.setattr(ing_mod, "ingest_directory", _noop_ingest)
    async with AsyncSessionLocal() as db:
        empty = await ret_mod.hybrid_retrieve(
            "anything",
            db,
            doc_type_filter="__definitely_missing_doc_type__",
            user_id=999999,
        )
        assert empty == []
        assert len(called) == 1


async def test_ingestion_parse_and_ingest_directory(tmp_path):
    md_file = tmp_path / "clinic_faq.md"
    md_file.write_text("# Clinic FAQ\n## \n## Visiting Hours\nOpen 9 AM to 5 PM.\n", encoding="utf-8")
    txt_file = tmp_path / "notes.txt"
    txt_file.write_text("General clinic note without headings.", encoding="utf-8")
    ignored_file = tmp_path / "ignore.json"
    ignored_file.write_text("{}", encoding="utf-8")

    chunks = ing_mod.parse_markdown_document(str(md_file))
    assert any(c.section == "Visiting Hours" for c in chunks)

    with pytest.raises(FileNotFoundError):
        await ing_mod.ingest_directory(str(tmp_path / "missing_dir"), AsyncMock(), reindex=False)

    mock_db = MagicMock()
    mock_db.execute = AsyncMock()
    mock_db.commit = AsyncMock()
    mock_db.add = MagicMock()

    res = await ing_mod.ingest_directory(str(tmp_path), mock_db, reindex=True)
    assert res["status"] == "success"
    assert res["documents_ingested"] == 2
    assert mock_db.execute.await_count == 1
    assert mock_db.commit.await_count == 2


async def test_sources_contracts_matching_csv_markdown_postgres_and_registry(tmp_path, monkeypatch):
    # Contracts
    rec = EvidenceRecord(
        source_id="src1",
        record_id="r1",
        title="T",
        section="S",
        content="C",
        category="cat",
    )
    assert rec.to_dict()["doc_id"] == "r1"

    # Matching
    assert is_doctor_specific_fee_request("hi", {"doctor_name": "Sarah"}) is True
    assert is_doctor_specific_fee_request("hello", {}) is False
    assert is_doctor_specific_fee_request("what is her consultation fee?", {}) is True
    assert is_doctor_specific_fee_request("Sarah Johnson fee", {}) is True
    assert is_doctor_specific_fee_request("what fee applies?", {}) is False

    # CsvKnowledgeSource validation errors
    for bad_cfg in [
        {"path": "a.csv", "field_mapping": {"a": "b"}},
        {"source_id": "s", "path": "", "field_mapping": {"a": "b"}},
        {"source_id": "s", "path": "a.csv", "field_mapping": {}},
        {"source_id": "s", "path": "a.csv", "field_mapping": {"patient_email": "Email"}},
        {"source_id": "s", "path": "a.csv", "field_mapping": {"service": "Svc"}, "category": "medical"},
    ]:
        with pytest.raises(ValueError):
            CsvKnowledgeSource.from_config(bad_cfg)

    valid_csv_src = CsvKnowledgeSource.from_config(
        {
            "source_id": "csv-1",
            "path": str(tmp_path / "missing.csv"),
            "field_mapping": {"doctor_name": "Doctor", "fee": "Fee"},
        }
    )
    # Route mismatch & missing file -> []
    assert await valid_csv_src.retrieve(SourceRequest(query="fee", routes=["website_help"])) == []
    assert await valid_csv_src.retrieve(SourceRequest(query="fee", routes=["doctor_service_lookup"])) == []

    # Oversized CSV check (patch csv_source.Path only so PosixPath.stat stays untouched)
    big_csv = tmp_path / "big.csv"
    big_csv.write_text("Doctor,Fee\n", encoding="utf-8")

    class _FakeBigPath:
        def __init__(self, _p):
            pass

        def is_absolute(self):
            return True

        def is_file(self):
            return True

        def stat(self):
            return SimpleNamespace(st_size=11 * 1024 * 1024)

    big_src = CsvKnowledgeSource("csv-big", str(big_csv), {"doctor_name": "Doctor"})
    with monkeypatch.context() as mp:
        mp.setattr(csv_source_mod, "Path", _FakeBigPath)
        with pytest.raises(CsvSchemaError):
            await big_src.retrieve(SourceRequest(query="fee", routes=["doctor_service_lookup"]))

    # Empty CSV (no headers)
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("", encoding="utf-8")
    assert (
        await CsvKnowledgeSource("csv-e", str(empty_csv), {"doctor_name": "Doctor"}).retrieve(
            SourceRequest(query="sarah", routes=["doctor_service_lookup"])
        )
        == []
    )

    # Mismatched headers -> CsvSchemaError
    bad_hdr = tmp_path / "bad_hdr.csv"
    bad_hdr.write_text("Other,Col\n1,2\n", encoding="utf-8")
    with pytest.raises(CsvSchemaError):
        await CsvKnowledgeSource("csv-h", str(bad_hdr), {"doctor_name": "Doctor"}).retrieve(
            SourceRequest(query="sarah", routes=["doctor_service_lookup"])
        )

    # > 50000 rows -> CsvSchemaError
    many_csv = tmp_path / "many.csv"
    many_csv.write_text("Doctor\n" + ("Alice\n" * 50001), encoding="utf-8")
    with pytest.raises(CsvSchemaError):
        await CsvKnowledgeSource("csv-many", str(many_csv), {"doctor_name": "Doctor"}).retrieve(
            SourceRequest(query="alice", routes=["doctor_service_lookup"])
        )

    # Valid CSV + doctor fee filtering + empty row values skipped
    good_csv = tmp_path / "doctors.csv"
    good_csv.write_text(
        "Doctor,Specialty,Fee\nDr. Sarah Jenkins,Cardiology,$150\nDr. John Lee,Neurology,$180\n,,\n",
        encoding="utf-8",
    )
    good_src = CsvKnowledgeSource(
        "csv-good", str(good_csv), {"doctor_name": "Doctor", "specialty": "Specialty", "fee": "Fee"}
    )
    assert (
        await good_src.retrieve(SourceRequest(query="doctor fee", routes=["doctor_service_lookup"]))
        == []
    )
    csv_hits = await good_src.retrieve(
        SourceRequest(
            query="Sarah Jenkins consultation fee",
            routes=["doctor_service_lookup"],
            entities={"doctor_name": "Sarah"},
        )
    )
    assert len(csv_hits) == 1
    assert "Sarah Jenkins" in csv_hits[0].content

    # MarkdownKnowledgeSource errors and synonym/navigation branches
    with pytest.raises(ValueError):
        MarkdownKnowledgeSource("m-bad", "invalid_cat", [])

    md_app = tmp_path / "app.md"
    md_app.write_text(
        "# PulseCare Portal\nIntro text.\n## Directory\nUse the Doctors page to locate a specialist.\n",
        encoding="utf-8",
    )
    md_plain = tmp_path / "plain.md"
    md_plain.write_text("blood pressure hypertension diabetes hba1c melanoma abcde", encoding="utf-8")
    md_empty = tmp_path / "empty.md"
    md_empty.write_text("   ", encoding="utf-8")

    app_src = MarkdownKnowledgeSource("md-app", "application", [str(tmp_path / "missing.md"), str(md_empty), str(md_app)])
    assert await app_src.retrieve(SourceRequest(query="hi", routes=["health_general"])) == []
    app_hits = await app_src.retrieve(SourceRequest(query="find a doctor specialist", routes=["website_help"]))
    assert len(app_hits) == 1

    med_src = MarkdownKnowledgeSource("md-med", "medical", [str(md_plain)])
    med_hits = await med_src.retrieve(
        SourceRequest(query="bp diabetic mole melanoma check", routes=["health_general"])
    )
    assert len(med_hits) == 1

    # PostgresToolKnowledgeSource branches
    pg_src = PostgresToolKnowledgeSource()
    assert await pg_src.retrieve(SourceRequest(query="x", routes=["website_help"], db=None)) == []
    async with AsyncSessionLocal() as db:
        assert (
            await pg_src.retrieve(
                SourceRequest(query="what is doctor fee", routes=["doctor_service_lookup"], db=db)
            )
            == []
        )
        pg_hits = await pg_src.retrieve(
            SourceRequest(
                query="list cardiology doctor and cardiac services",
                routes=["doctor_service_lookup"],
                entities={"specialty": "Cardiology"},
                db=db,
            )
        )
        assert len(pg_hits) >= 1

    # SourceRegistry & build_source_registry
    reg = SourceRegistry([pg_src])
    with pytest.raises(ValueError):
        reg.register(pg_src)

    class _FailingSource:
        source_id = "broken-src"

        async def retrieve(self, _request):
            raise RuntimeError("boom")

    reg.register(_FailingSource())
    res = await reg.retrieve(SourceRequest(query="x", routes=["website_help"], db=None))
    assert res.failed_sources == ["broken-src"]

    for bad_cfg_obj in [
        SimpleNamespace(
            CHATBOT_CSV_SOURCES_JSON="not-json",
            PULSECARE_KNOWLEDGE_FILES_JSON="[]",
            MEDICAL_KNOWLEDGE_FILES_JSON="[]",
        ),
        SimpleNamespace(
            CHATBOT_CSV_SOURCES_JSON='{"not": "list"}',
            PULSECARE_KNOWLEDGE_FILES_JSON="[123]",
            MEDICAL_KNOWLEDGE_FILES_JSON="not-json",
        ),
        SimpleNamespace(
            CHATBOT_CSV_SOURCES_JSON='[{"source_id": "s", "path": "x.csv", "field_mapping": {"a": "A"}}, {"bad": 1}]',
            PULSECARE_KNOWLEDGE_FILES_JSON='["knowledge_base/pulsecare_faq.md"]',
            MEDICAL_KNOWLEDGE_FILES_JSON='["knowledge_base/medical_guidelines.md"]',
        ),
    ]:
        built = build_source_registry(bad_cfg_obj)
        assert isinstance(built, SourceRegistry)


async def test_llm_diagnostics_providers_mock_and_stream(monkeypatch):
    # _safe_provider_diagnostic branches
    class _ExcCode(Exception):
        code = 429
        status = "RESOURCE_EXHAUSTED"

    assert "HTTP 429" in llm_mod._safe_provider_diagnostic(_ExcCode())
    assert "RESOURCE_EXHAUSTED" in llm_mod._safe_provider_diagnostic(_ExcCode())

    class _ExcResp(Exception):
        @property
        def code(self):
            raise AttributeError("broken")

        @property
        def status_code(self):
            raise AttributeError("broken")

        response = SimpleNamespace(status_code=503)

        @property
        def status(self):
            raise AttributeError("broken")

        reason = "UNAVAILABLE"

    diag = llm_mod._safe_provider_diagnostic(_ExcResp())
    assert "HTTP 503" in diag and "UNAVAILABLE" in diag

    class _ExcBrokenResp(Exception):
        @property
        def response(self):
            raise RuntimeError("no resp")

    assert llm_mod._safe_provider_diagnostic(_ExcBrokenResp()) == ""

    # Mock completion branches
    monkeypatch.setattr(settings, "LLM_PROVIDER", "mock")
    for msg in [
        "show my appointment and chest pain and fever and doctor and medicine and pulsecare and diabetes",
        "tell me about it",
        "hello",
        "quantum chromodynamics trivia",
    ]:
        out = await llm_mod.generate_completion(
            msg, system_prompt="Classify the latest message into intents"
        )
        assert "intents" in out

    for legacy_q in [
        "check my visit schedule",
        "book an appointment with cardiologist doctor",
        "amoxicillin dosage",
        "fever cough rash",
        "insurance faq policy cancel hours fee",
        "blood pressure hypertension health",
        "hello good morning",
        "weather forecast today",
        "random clinic inquiry",
    ]:
        route_out = await llm_mod.generate_completion(
            f"Classify the user query into one or more routes: {legacy_q}"
        )
        assert json.loads(route_out)

    assert "PulseCare" in await llm_mod.generate_completion("good morning")
    assert "mock LLM" in await llm_mod.generate_completion("tell me about fever")

    # Stream completion yields chunks
    chunks = [c async for c in llm_mod.stream_completion("hello there")]
    assert "".join(chunks).startswith("Hello!")

    # Provider validation errors
    monkeypatch.setattr(settings, "LLM_PROVIDER", "unsupported")
    with pytest.raises(ValueError):
        await llm_mod.generate_completion("hi")

    monkeypatch.setattr(settings, "LLM_PROVIDER", "gemini")
    monkeypatch.setattr(settings, "LLM_API_KEY", "")
    with pytest.raises(RuntimeError):
        await llm_mod.generate_completion("hi")

    monkeypatch.setattr(settings, "LLM_API_KEY", "fake-key")
    with pytest.raises(ValueError):
        await llm_mod.generate_completion("hi", temperature=3.5)

    # Gemini provider mocked (with history+evidence, plain, empty response, timeout)
    gemini_reply_text = "Gemini answer"

    class _FakeGenAI:
        class Client:
            def __init__(self, **_kwargs):
                async def _gen_content(**_kw):
                    return SimpleNamespace(text=gemini_reply_text)

                async def _aclose():
                    return None

                self.aio = SimpleNamespace(
                    models=SimpleNamespace(generate_content=_gen_content),
                    aclose=_aclose,
                )

    class _FakeTypes:
        HttpOptions = lambda **kw: kw
        Content = lambda **kw: kw
        Part = lambda **kw: kw
        GenerateContentConfig = lambda **kw: kw

    _FakeGenAI.types = _FakeTypes
    google_pkg = types.ModuleType("google")
    google_pkg.genai = _FakeGenAI
    monkeypatch.setitem(sys.modules, "google", google_pkg)
    monkeypatch.setitem(sys.modules, "google.genai", _FakeGenAI)
    monkeypatch.setitem(sys.modules, "google.genai.types", _FakeTypes)

    assert (
        await llm_mod.generate_completion(
            "hi",
            system_prompt="sys",
            conversation_history=[{"role": "assistant", "content": "prev"}],
            evidence="ev",
        )
        == "Gemini answer"
    )
    assert await llm_mod.generate_completion("hi") == "Gemini answer"

    gemini_reply_text = "   "
    with pytest.raises(llm_mod.LLMProviderError):
        await llm_mod.generate_completion("hi")

    # OpenAI provider mocked
    monkeypatch.setattr(settings, "LLM_PROVIDER", "openai")
    openai_reply_text = "OpenAI answer"

    class _FakeAsyncOpenAI:
        def __init__(self, **_kwargs):
            async def _create(**_kw):
                return SimpleNamespace(
                    choices=[SimpleNamespace(message=SimpleNamespace(content=openai_reply_text))]
                )

            self.chat = SimpleNamespace(completions=SimpleNamespace(create=_create))

        async def close(self):
            return None

    monkeypatch.setitem(
        sys.modules, "openai", types.SimpleNamespace(AsyncOpenAI=_FakeAsyncOpenAI)
    )
    assert (
        await llm_mod.generate_completion(
            "hi",
            system_prompt="sys",
            conversation_history=[{"role": "user", "content": "prev"}],
            evidence="ev",
        )
        == "OpenAI answer"
    )
    assert await llm_mod.generate_completion("hi") == "OpenAI answer"

    openai_reply_text = ""
    with pytest.raises(llm_mod.LLMProviderError):
        await llm_mod.generate_completion("hi")

    async def _timeout_openai(*_a, **_kw):
        raise asyncio.TimeoutError()

    monkeypatch.setattr(llm_mod, "_generate_openai", _timeout_openai)
    with pytest.raises(llm_mod.LLMProviderError, match="timed out"):
        await llm_mod.generate_completion("hi")

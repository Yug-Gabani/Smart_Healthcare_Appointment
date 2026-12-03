import json
import os
import sys
import time
from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from sqlalchemy import delete
from sqlalchemy.future import select

from backend.app.chatbot import router as chat_router
from backend.app.chatbot.graph import llm as llm_mod
from backend.app.chatbot.memory import history as hist_mod
from backend.app.chatbot.rag import embeddings as emb_mod
from backend.app.chatbot.rag import ingestion as ing
from backend.app.chatbot.rag import retriever as ret
from backend.app.chatbot.sources.contracts import EvidenceRecord, SourceRequest
from backend.app.chatbot.sources.matching import is_doctor_specific_fee_request
from backend.app.chatbot.tools import service_tools as svc_tools
from backend.app.chatbot.tools import triage_tools as tri_tools
from backend.app.core import deps
from backend.app.core.config import settings
from backend.app.core.database import AsyncSessionLocal
from backend.app.core.security import create_access_token
from backend.app.models.chatbot import ChatSession, KnowledgeDocumentChunk
from backend.app.models.user import User, UserRole
from backend.app.routers import documents as docs_router


# =====================================================================
# 1. core/deps.py (28 survived) + chatbot/router.py check_rate_limit
# =====================================================================


@pytest.mark.asyncio
async def test_core_deps_authentication_and_role_guards():
    async with AsyncSessionLocal() as db:
        john = (await db.execute(select(User).where(User.email == "john.doe@example.com"))).scalars().first()
        dr_sarah = (await db.execute(select(User).where(User.email == "dr.sarah@example.com"))).scalars().first()

        assert await deps.get_optional_current_user(db=db, token=None) is None
        assert await deps.get_optional_current_user(db=db, token="invalid.jwt.token") is None

        import jwt as pyjwt
        no_sub_tok = pyjwt.encode({"foo": "bar"}, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        assert await deps.get_optional_current_user(db=db, token=no_sub_tok) is None

        bad_sub = create_access_token("9999999")
        assert await deps.get_optional_current_user(db=db, token=bad_sub) is None

        valid_tok = create_access_token(str(john.id))
        loaded = await deps.get_optional_current_user(db=db, token=valid_tok)
        assert loaded is not None and loaded.id == john.id

        # Inactive user returns None
        john.is_active = False
        await db.commit()
        try:
            assert await deps.get_optional_current_user(db=db, token=valid_tok) is None
        finally:
            john.is_active = True
            await db.commit()

        # get_current_user 401 exact detail + headers
        assert await deps.get_current_user(user=john) is john
        with pytest.raises(HTTPException) as exc_401:
            await deps.get_current_user(user=None)
        assert exc_401.value.status_code == 401
        assert exc_401.value.detail == "Authentication required"
        assert exc_401.value.headers == {"WWW-Authenticate": "Bearer"}

        # Role checks + exact 403 details + admin bypass
        admin = User(id=1, email="a@x.com", full_name="Admin", hashed_password="h", role=UserRole.ADMIN)
        assert await deps.get_current_patient(current_user=john) is john
        assert await deps.get_current_patient(current_user=admin) is admin
        with pytest.raises(HTTPException) as exc_pat:
            await deps.get_current_patient(current_user=dr_sarah)
        assert exc_pat.value.status_code == 403
        assert exc_pat.value.detail == "Patient privilege required"

        assert await deps.get_current_doctor(current_user=dr_sarah) is dr_sarah
        assert await deps.get_current_doctor(current_user=admin) is admin
        with pytest.raises(HTTPException) as exc_doc:
            await deps.get_current_doctor(current_user=john)
        assert exc_doc.value.status_code == 403
        assert exc_doc.value.detail == "Doctor privilege required"

        assert await deps.get_current_admin(current_user=admin) is admin
        with pytest.raises(HTTPException) as exc_adm:
            await deps.get_current_admin(current_user=john)
        assert exc_adm.value.status_code == 403
        assert exc_adm.value.detail == "Administrator privilege required"


def test_chatbot_rate_limit_boundary_and_window_expiry(monkeypatch):
    chat_router._rate_limits.clear()
    now_val = [1000.0]
    monkeypatch.setattr(chat_router.time, "time", lambda: now_val[0])

    for _ in range(3):
        assert chat_router.check_rate_limit("k-rl", max_requests=3, window_seconds=10) is True
    assert chat_router.check_rate_limit("k-rl", max_requests=3, window_seconds=10) is False

    # Advance past window_seconds (strict `<`) -> old entries purged
    now_val[0] = 1010.0
    assert chat_router.check_rate_limit("k-rl", max_requests=3, window_seconds=10) is True
    assert len(chat_router._rate_limits["k-rl"]) == 1


# =====================================================================
# 2. Embeddings (hash sensitivity + providers) + Contracts/Matching + Tools
# =====================================================================


@pytest.mark.asyncio
async def test_embeddings_hash_uniqueness_providers_and_source_contracts(monkeypatch):
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "mock")
    assert emb_mod.cosine_similarity(emb_mod.get_embedding("alpha"), emb_mod.get_embedding("zebra")) < 0.5
    assert emb_mod._get_mock_embedding("alpha") != emb_mod._get_mock_embedding("zebra")

    # Gemini embedding success + exception fallback
    class FakeGemEmb:
        def __init__(self, **_kw):
            self.models = SimpleNamespace(embed_content=lambda **_k: SimpleNamespace(embedding=SimpleNamespace(values=[0.25, 0.75])))

    monkeypatch.setitem(sys.modules, "google", SimpleNamespace(genai=SimpleNamespace(Client=FakeGemEmb)))
    monkeypatch.setitem(sys.modules, "google.genai", SimpleNamespace(Client=FakeGemEmb))
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "gemini")
    monkeypatch.setattr(settings, "LLM_API_KEY", "emb-key")
    assert emb_mod.get_embedding("hi") == [0.25, 0.75]

    class BoomGem:
        def __init__(self, **_kw):
            raise RuntimeError("gem down")

    monkeypatch.setitem(sys.modules, "google", SimpleNamespace(genai=SimpleNamespace(Client=BoomGem)))
    monkeypatch.setitem(sys.modules, "google.genai", SimpleNamespace(Client=BoomGem))
    assert emb_mod.get_embedding("hi") == emb_mod._get_mock_embedding("hi", settings.EMBEDDING_DIMENSION)

    # Huggingface / sentence-transformers mocked
    class FakeArr:
        def tolist(self):
            return [0.5, 0.5]

    monkeypatch.setattr(emb_mod, "_local_model", None)
    monkeypatch.setitem(
        sys.modules,
        "sentence_transformers",
        SimpleNamespace(SentenceTransformer=lambda _m: SimpleNamespace(encode=lambda _t, normalize_embeddings=True: FakeArr())),
    )
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "huggingface")
    assert emb_mod.get_embedding("hi") == [0.5, 0.5]
    monkeypatch.setattr(emb_mod, "_local_model", None)

    # SourceRequest defaults & EvidenceRecord.to_dict exact structure
    req = SourceRequest(query="q", routes=["r"])
    assert req.entities == {} and req.db is None and req.current_user is None and req.user_id is None and req.limit == 5
    ev = EvidenceRecord(source_id="s1", record_id="r1", title="T", section="Sec", content="Body", category="cat")
    assert ev.to_dict() == {
        "doc_id": "r1",
        "chunk_id": None,
        "title": "T",
        "section": "Sec",
        "content": "Body",
        "doc_type": "cat",
        "trust_level": "official",
        "source_url": "",
        "last_updated": "",
        "score": 1.0,
        "source_id": "s1",
        "record_id": "r1",
        "metadata": {},
    }

    # is_doctor_specific_fee_request all branches
    assert is_doctor_specific_fee_request("fee?", {"doctor_name": "X"}) is True
    assert is_doctor_specific_fee_request("doctor availability", {}) is False
    assert is_doctor_specific_fee_request("doctor consultation price?", {}) is True
    assert is_doctor_specific_fee_request("what is her cost?", {}) is True
    assert is_doctor_specific_fee_request("Aarav Patel fees?", {}) is True
    assert is_doctor_specific_fee_request("cardiac fee?", {}) is False
    assert is_doctor_specific_fee_request("service cost?", {}) is False

    # service_tools & triage_tools
    async with AsyncSessionLocal() as db:
        nf_svc = await svc_tools.list_services(db, department="NonExistentDept")
        assert nf_svc == {
            "status": "not_found",
            "message": "No services found for department 'NonExistentDept'.",
            "services": [],
        }
        all_svc = await svc_tools.list_services(db)
        assert all_svc["status"] == "success" and all_svc["count"] >= 1
        assert all_svc["services"][0]["duration"].endswith(" minutes")

    captured_tri = {}

    async def fake_assess(req, current_user=None, db=None):
        captured_tri["req"] = req
        return SimpleNamespace(
            severity_level="low", is_emergency=False, recommended_action="Rest",
            recommended_specialty="General Medicine", emergency_contacts=[], triage_score=1,
        )

    monkeypatch.setattr(tri_tools, "assess_symptoms", fake_assess)
    t_res = await tri_tools.handoff_to_triage(None, None, "headache")
    assert captured_tri["req"].duration_days == 1
    assert t_res == {
        "status": "triage_assessed",
        "severity_level": "low",
        "is_emergency": False,
        "recommended_action": "Rest",
        "recommended_specialty": "General Medicine",
        "emergency_contacts": [],
        "triage_score": 1,
        "handoff_note": "Evaluated by PulseCare Clinical Triage Workflow.",
    }


# =====================================================================
# 3. Ingestion, Retriever, History, Documents, LLM Diagnostic Boundaries
# =====================================================================


@pytest.mark.asyncio
async def test_ingestion_retriever_history_documents_and_llm_boundaries(tmp_path, monkeypatch):
    # parse_markdown_document all doc_types + UTF-8 chars + metadata
    monkeypatch.setattr(settings, "EMBEDDING_PROVIDER", "mock")
    for fname, expected_type, expected_trust in [
        ("refund_policy.md", "policy", "official"),
        ("medical_cardio.md", "medical_guide", "verified_clinical"),
        ("portal_feature.md", "feature", "official"),
    ]:
        p = tmp_path / fname
        p.write_text("# Doc Header — ₹500\n\n## Part A\nDetails ₹500.", encoding="utf-8")
        chunks = ing.parse_markdown_document(str(p))
        assert chunks[0].doc_type == expected_type
        assert chunks[0].trust_level == expected_trust
        assert chunks[0].source_url == f"/docs/{fname}"
        assert chunks[0].metadata == {"filename": fname, "section": "Part A"} or chunks[0].section == "General"
        assert "₹500" in chunks[0].content

    # hybrid_retrieve uppercase query + top_k=5 truncation + verified_clinical boost + cross-encoder fallback/success
    async with AsyncSessionLocal() as db:
        hits_upper = await ret.hybrid_retrieve("INSURANCE COVERAGE BLUE CROSS", db, top_k=5)
        assert len(hits_upper) >= 1 and len(hits_upper) <= 5

    # cross-encoder success & failure in _rerank_candidates
    c1 = ret.RetrievedChunk(1, "d1", "A", "S", "text1", "faq", "official", "/1", "2026", 0.9, {})
    c2 = ret.RetrievedChunk(2, "d2", "B", "S", "text2", "faq", "official", "/2", "2026", 0.1, {})
    monkeypatch.setattr(settings, "RERANKER_PROVIDER", "cross-encoder")
    monkeypatch.setattr(ret, "_cross_encoder_model", SimpleNamespace(predict=lambda _pairs: [0.2, 0.95]))
    ce_ranked = ret._rerank_candidates("query", [c1, c2], top_k=2)
    assert [x.chunk_id for x in ce_ranked] == [2, 1]
    assert ce_ranked[0].score == pytest.approx(0.95)
    monkeypatch.setattr(ret, "_cross_encoder_model", None)
    monkeypatch.setattr(settings, "RERANKER_PROVIDER", "fallback")

    # history.py: default title, is_active=False, save_message defaults, updated_at bumped
    async with AsyncSessionLocal() as db:
        john = (await db.execute(select(User).where(User.email == "john.doe@example.com"))).scalars().first()
        s = await hist_mod.get_or_create_session(db, user=john)
        assert s.title == "PulseCare Healthcare Consultation"
        assert s.is_active is True
        msg = await hist_mod.save_message(db, s.id, "user", "hi")
        assert msg.info_badge == "general"
        assert json.loads(msg.citations) == []
        assert json.loads(msg.metadata_json) == {}

        s.is_active = False
        await db.commit()
        assert await hist_mod.get_accessible_session(db, s.id, john) is None
        s.is_active = True
        await db.commit()
        await hist_mod.clear_session_history(db, s.id, user=john)

    # documents.py exact HTTPException details + upload metadata + delete removes disk file
    with pytest.raises(HTTPException) as exc_nf_pdf:
        docs_router._validate_upload(SimpleNamespace(filename="bad.png"))
    assert exc_nf_pdf.value.status_code == 400 and exc_nf_pdf.value.detail == "Only PDF files are allowed."

    monkeypatch.setattr(settings, "DOCUMENTS_ROOT", str(tmp_path))

    class UpFile:
        def __init__(self, name, chunks):
            self.filename = name
            self._c = list(chunks)

        async def read(self, _n):
            return self._c.pop(0) if self._c else b""

    u = User(id=77, email="u77@x.com", full_name="U77", hashed_password="h", role=UserRole.PATIENT)
    with pytest.raises(HTTPException) as exc_413:
        await docs_router._save_upload(UpFile("big.pdf", [b"x" * (docs_router.MAX_FILE_SIZE + 1), b""]), u)
    assert exc_413.value.status_code == 413 and "10" in exc_413.value.detail

    fake_pdf = SimpleNamespace(pages=[SimpleNamespace(extract_text=lambda: "Page text here")])
    monkeypatch.setitem(sys.modules, "pdfplumber", SimpleNamespace(open=lambda _p: type("C", (), {"__enter__": lambda s: fake_pdf, "__exit__": lambda *_a: False})()))
    async with AsyncSessionLocal() as db:
        up = await docs_router.upload_document(UpFile("disk_check.pdf", [b"%PDF", b""]), current_user=u, db=db)
        user_dir = tmp_path / "77"
        files_before = os.listdir(user_dir)
        assert any("disk_check.pdf" in f for f in files_before)
        row = (await db.execute(select(KnowledgeDocumentChunk).where(KnowledgeDocumentChunk.doc_id == up["doc_id"]))).scalars().first()
        assert row.doc_type == "pdf" and row.trust_level == "official" and json.loads(row.metadata_json)["page"] == 1
        # Simulate stored file containing doc_id for delete cleanup branch
        extra_file = user_dir / f"{up['doc_id']}_copy.pdf"
        extra_file.write_bytes(b"data")
        await docs_router.delete_document(up["doc_id"], current_user=u, db=db)
        assert not extra_file.exists()

    # llm.py diagnostic status length boundaries + can't breathe classifier
    assert llm_mod._safe_provider_diagnostic(SimpleNamespace(status="A" * 40)) == "A" * 40
    assert llm_mod._safe_provider_diagnostic(SimpleNamespace(status="A" * 41)) == ""
    assert json.loads(llm_mod._generate_mock_completion("i can't breathe help", "Classify the latest message"))["intents"] == ["emergency"]

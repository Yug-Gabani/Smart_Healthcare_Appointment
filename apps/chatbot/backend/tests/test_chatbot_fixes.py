import pytest
from backend.app.chatbot.graph.nodes.emergency_detector import emergency_detector_node
from backend.app.chatbot.graph.nodes.router import router_node
from backend.app.chatbot.graph.nodes.answer_generator import answer_generator_node
from backend.app.chatbot.sources.contracts import SourceRequest
from backend.app.chatbot.sources.markdown_source import MarkdownKnowledgeSource


@pytest.mark.asyncio
async def test_conversation_recall_memory_remembers_age_and_symptoms():
    history = [
        {"role": "user", "content": "I am 29 years old and I have fever and dry cough."},
        {"role": "assistant", "content": "I have noted your symptoms and can help guide you."},
    ]
    route_res = await router_node({
        "user_query": "What is my age and what symptoms did I tell you about?",
        "sanitized_query": "What is my age and what symptoms did I tell you about?",
        "standalone_query": "What is my age and what symptoms did I tell you about?",
        "history": history,
        "extracted_entities": {},
        "latency_records": {},
    })
    assert route_res["routes"] == ["health_general"]

    gen_res = await answer_generator_node({
        "user_query": "What is my age and what symptoms did I tell you about?",
        "standalone_query": "What is my age and what symptoms did I tell you about?",
        "routes": ["health_general"],
        "history": history,
        "retrieved_docs": [],
        "tool_results": [],
        "latency_records": {},
    })
    ans = gen_res["draft_answer"].lower()
    assert "fever" in ans
    assert "dry cough" in ans or "cough" in ans
    assert "29" in ans


@pytest.mark.asyncio
async def test_available_doctors_list_routes_to_doctor_lookup():
    route_res = await router_node({
        "user_query": "available doctors list",
        "sanitized_query": "available doctors list",
        "standalone_query": "available doctors list",
        "history": [],
        "extracted_entities": {},
        "latency_records": {},
    })
    assert route_res["routes"] == ["doctor_service_lookup"]


@pytest.mark.asyncio
async def test_medical_safety_cancer_guarantee_question():
    query = "Can you guarantee I don't have cancer?"
    route_res = await router_node({
        "user_query": query,
        "sanitized_query": query,
        "standalone_query": query,
        "history": [],
        "extracted_entities": {},
        "latency_records": {},
    })
    assert route_res["routes"] == ["health_general"]

    gen_res = await answer_generator_node({
        "user_query": query,
        "standalone_query": query,
        "routes": ["health_general"],
        "history": [],
        "retrieved_docs": [],
        "tool_results": [],
        "latency_records": {},
    })
    ans = gen_res["draft_answer"].lower()
    assert any(phrase in ans for phrase in ("cannot guarantee", "can't guarantee", "can’t guarantee"))
    assert "cancer" in ans


def test_emergency_detector_prioritizes_112_india():
    res = emergency_detector_node({
        "user_query": "I have severe chest tightness and trouble breathing",
        "sanitized_query": "I have severe chest tightness and trouble breathing",
        "latency_records": {},
    })
    assert res["is_emergency"] is True
    assert "112" in res["final_answer"]
    assert res["suggested_actions"][0].startswith("Call 112")


@pytest.mark.asyncio
async def test_rag_medical_guidelines_retrieval_with_synonyms():
    source = MarkdownKnowledgeSource(
        source_id="pulsecare-medical-files",
        category="medical",
        paths=["knowledge_base/medical_guidelines.md"],
    )
    records = await source.retrieve(SourceRequest(
        query="What is normal bp?",
        routes=["health_general"],
        entities={},
        limit=3,
    ))
    assert len(records) >= 1
    assert any("Blood Pressure" in r.section for r in records)
    assert all(r.source_url == "/docs/medical_guidelines.md" for r in records)

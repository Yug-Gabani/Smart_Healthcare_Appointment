import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pytest
from fastapi.testclient import TestClient
import chatbot
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def _offline_llm(monkeypatch):
    # Force deterministic offline fallback so tests never hang on external LLM network calls
    monkeypatch.setattr(chatbot, "get_llm", lambda **kwargs: None)


def test_chatbot_message_and_session_memory():
    res = client.post("/chatbot/message", json={"message": "How do I book an appointment?"})
    assert res.status_code == 200
    data = res.json()
    assert data["session_id"]
    assert data["info_badge"] == "verified"
    assert len(data["citations"]) >= 1
    assert data["is_emergency"] is False

    del_res = client.delete(f"/chatbot/sessions/{data['session_id']}")
    assert del_res.status_code == 200


def test_chatbot_emergency_detection():
    res = client.post("/chatbot/message", json={"message": "I have severe chest pain and cannot breathe"})
    assert res.status_code == 200
    data = res.json()
    assert data["is_emergency"] is True
    assert data["route"] == "emergency"


def test_chatbot_stream_and_feedback():
    res = client.post("/chatbot/stream", json={"message": "Tell me about the pharmacy"})
    assert res.status_code == 200
    assert "event: metadata" in res.text
    assert "event: token" in res.text
    assert "event: done" in res.text

    fb = client.post("/chatbot/feedback", json={"message_id": 1, "rating": "thumbs_up"})
    assert fb.status_code == 200


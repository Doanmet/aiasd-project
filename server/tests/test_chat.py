"""Tests for the chatbot and answer reports."""

import uuid

import requests
from fastapi.testclient import TestClient

from server.chat import reports
from server.course_login import auth_header_for_tests
from server.main import app

client = TestClient(app)


def someone() -> tuple[str, dict[str, str]]:
    email = f"chat-{uuid.uuid4().hex}@example.com"
    return email, auth_header_for_tests(client, email)


def test_TC_012_02_the_chatbot_answers_a_signed_in_user(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "fake-model")
    monkeypatch.setattr("server.chat._ask_model", lambda message: "Use Discussions to make a post.")
    _, headers = someone()
    response = client.post("/chat", json={"message": "How do I create a post?"}, headers=headers)
    assert response.status_code == 200
    assert response.json() == {"answer": "Use Discussions to make a post."}


def test_TC_012_03_the_chatbot_requires_a_login(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "fake-model")
    response = client.post("/chat", json={"message": "How do I use resources?"})
    assert response.status_code == 401


def test_TC_012_04_the_chatbot_returns_429_after_the_daily_limit(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "fake-model")
    monkeypatch.setattr("server.chat.reserve_chat_message", lambda user, day, limit: False)
    _, headers = someone()
    response = client.post("/chat", json={"message": "How do I use resources?"}, headers=headers)
    assert response.status_code == 429


def test_TC_012_05_the_chatbot_returns_503_when_the_model_is_unavailable(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_MODEL", "fake-model")

    def unavailable(_message: str) -> str:
        raise requests.ConnectionError("fake model unavailable")

    monkeypatch.setattr("server.chat._ask_model", unavailable)
    _, headers = someone()
    response = client.post("/chat", json={"message": "How do I use resources?"}, headers=headers)
    assert response.status_code == 503


def test_TC_013_02_a_signed_in_user_can_report_a_chatbot_answer(monkeypatch):
    saved = []
    monkeypatch.setattr(
        "server.chat.save_state", lambda name, value: saved.append((name, value.copy()))
    )
    reports.clear()
    _, headers = someone()
    response = client.post(
        "/chat/report",
        json={"answer": "An inaccurate answer", "reason": "This information is incorrect."},
        headers=headers,
    )
    assert response.status_code == 201
    assert response.json() == {"received": True}
    assert reports[-1]["answer"] == "An inaccurate answer"
    assert reports[-1]["reason"] == "This information is incorrect."
    assert reports[-1]["user"].startswith("chat-")
    assert saved[0][0] == "chat_reports"


def test_reporting_an_answer_requires_a_login():
    response = client.post(
        "/chat/report",
        json={"answer": "An inaccurate answer", "reason": "This information is incorrect."},
    )
    assert response.status_code == 401

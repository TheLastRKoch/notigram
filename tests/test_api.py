import pytest
from fastapi.testclient import TestClient

import main


@pytest.fixture
def client():
    with TestClient(main.app) as c:
        yield c


def test_health(client):
    assert client.get("/health").status_code == 200


def test_send_requires_api_key(client):
    resp = client.post("/send", json={"title": "t", "body": "b"})
    assert resp.status_code == 401


def test_send_rejects_wrong_api_key(client):
    resp = client.post(
        "/send",
        json={"title": "t", "body": "b"},
        headers={"X-API-Key": "wrong"},
    )
    assert resp.status_code == 401


def test_send_missing_chat_id(client):
    resp = client.post(
        "/send",
        json={"title": "t", "body": "b"},
        headers={"X-API-Key": "test-api-key-0123456789"},
    )
    assert resp.status_code == 400


def test_send_ok(client, monkeypatch):
    async def fake_send(bot_token, chat_id, text, parse_mode):
        return {"ok": True, "result": {"message_id": 42}}

    monkeypatch.setattr(main, "send_message", fake_send)
    resp = client.post(
        "/send",
        json={"title": "Deploy", "body": "done", "chat_id": "123"},
        headers={"X-API-Key": "test-api-key-0123456789"},
    )
    assert resp.status_code == 200
    assert resp.json() == {"ok": True, "message_id": 42}

from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_chat_uses_mocked_agent(monkeypatch):
    def fake_run_agent(message):
        return {
            "answer": "Mock answer",
            "tool_calls": 1,
            "input_tokens": 12,
            "output_tokens": 8,
        }
    monkeypatch.setattr(main, "run_agent", fake_run_agent)
    response = client.post("/chat", json={"message": "Calculate 2 + 2"})
    assert response.status_code == 200
    assert response.json()["answer"] == "Mock answer"

def test_oversized_input_rejected():
    response = client.post("/chat", json={"message": "x" * 2001})
    assert response.status_code == 422

def test_rate_limit(monkeypatch):
    monkeypatch.setattr(main, "RATE_LIMIT_REQUESTS", 1)
    monkeypatch.setattr(main, "run_agent", lambda message: {
        "answer": "ok", "tool_calls": 0, "input_tokens": 0, "output_tokens": 0
    })
    main._client_hits.clear()
    assert client.post("/chat", json={"message": "hello"}).status_code == 200
    assert client.post("/chat", json={"message": "again"}).status_code == 429
    main._client_hits.clear()

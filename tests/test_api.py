from fastapi.testclient import TestClient
from cryptopilot.api import app

def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_status_is_paper_only():
    with TestClient(app) as client:
        response = client.get("/api/v1/status")
    body = response.json()
    assert body["trading_mode"] == "paper"
    assert body["live_trading_enabled"] is False

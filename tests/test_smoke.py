"""Smoke tests for CI."""

from fastapi.testclient import TestClient


def test_health() -> None:
    from app import app

    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

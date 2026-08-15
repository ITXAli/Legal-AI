"""Tests for the public health endpoints."""


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_endpoint(client):
    response = client.get("/health/ready")
    assert response.status_code == 200
    body = response.json()
    assert body.get("status") == "ok"
    assert "env_loaded" in body

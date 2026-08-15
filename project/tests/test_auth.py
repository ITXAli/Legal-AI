"""Tests for API key authentication behavior."""


def test_protected_requires_auth(client):
    response = client.get("/protected")
    assert response.status_code == 401


def test_protected_allows_with_valid_key(client):
    headers = {"Authorization": "Bearer test-api-key"}
    response = client.get("/protected", headers=headers)
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_protected_rejects_invalid_key(client):
    headers = {"Authorization": "Bearer wrong-key"}
    response = client.get("/protected", headers=headers)
    assert response.status_code == 401

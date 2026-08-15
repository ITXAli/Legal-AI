"""Pytest fixtures for the application tests."""
from __future__ import annotations

import os
import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def set_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Ensure a predictable API key is available during tests."""
    monkeypatch.setenv("API_KEY", "test-api-key")


from app.main import app  # imported after fixtures definitions; app defers loading settings until startup


@pytest.fixture
def client() -> TestClient:
    """Test client with normal dependency behavior (no overrides)."""
    with TestClient(app) as c:
        yield c


@pytest.fixture
def client_with_auth_override() -> TestClient:
    """Test client that overrides the auth dependency to always allow access."""
    from app.dependencies import auth

    def _allow():
        return None

    app.dependency_overrides[auth.api_key_auth] = _allow
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.pop(auth.api_key_auth, None)

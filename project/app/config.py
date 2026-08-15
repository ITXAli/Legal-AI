"""Configuration via pydantic-settings.

This module intentionally requires required environment variables to be present
and raises a clear error if any are missing. It uses python-dotenv to load a
.env file when present but will also accept environment variables provided by
the execution environment.
"""
from __future__ import annotations

from typing import Any
import os

from pydantic_settings import BaseSettings
from pydantic import ValidationError
from dotenv import load_dotenv, find_dotenv


class Settings(BaseSettings):
    """Application settings loaded from environment.

    All fields are required and have no hardcoded defaults to avoid accidental
    insecure defaults in production.
    """

    api_key: str

    pass


def get_settings() -> Settings:
    """Load settings from environment and validate required variables.

    Raises:
        RuntimeError: if required environment variables are missing.
    """
    # Load a .env file when present; do not require one specifically — the
    # application will accept environment variables provided by the runtime
    # environment (e.g. Docker/Kubernetes). If variables are missing after
    # loading, raise a clear error.
    env_path = find_dotenv()
    if env_path:
        load_dotenv(env_path, override=False)

    try:
        settings = Settings()
    except ValidationError as exc:  # pragma: no cover - obvious error handling
        # Collect missing fields for a clearer error message
        missing = []
        for err in exc.raw_errors:
            try:
                missing.append(str(err.exc))
            except Exception:
                continue
        raise RuntimeError(
            "Missing required environment variables; see .env.example for required keys."
        ) from exc

    # Extra sanity: ensure API key isn't empty
    if not settings.api_key:
        raise RuntimeError("Environment variable API_KEY must be set and non-empty")

    return settings

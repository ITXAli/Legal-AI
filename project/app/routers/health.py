"""Health-check routes.

Public endpoints for liveness and readiness checks. These routes are
intentionally minimal and contain no business logic.
"""
from __future__ import annotations

from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/", include_in_schema=True)
async def health() -> dict[str, str]:
    """Liveness probe.

    Returns a simple status object. This endpoint is intentionally
    unauthenticated.
    """
    return {"status": "ok"}


@router.get("/ready")
async def ready(request: Request) -> dict[str, bool]:
    """Readiness probe.

    Confirms the application configuration has been loaded into
    `app.state.settings`.
    """
    settings_loaded = getattr(request.app.state, "settings", None) is not None
    return {"status": "ok", "env_loaded": settings_loaded}

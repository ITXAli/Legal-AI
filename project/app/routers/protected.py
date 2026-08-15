"""Simple protected route used by tests to validate auth dependency."""
from __future__ import annotations

from fastapi import APIRouter, Depends

from app.dependencies.auth import api_key_auth

router = APIRouter()


@router.get("/protected")
async def protected_route(_auth: None = Depends(api_key_auth)) -> dict[str, bool]:
    """A protected dummy endpoint that requires API key auth."""
    return {"ok": True}

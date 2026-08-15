"""API key authentication dependency.

Provides a dependency `api_key_auth` which validates a Bearer token against the
configured API key. This is dependency-injectable and can be overridden in
tests or omitted on routes that are public.
"""
from __future__ import annotations

from typing import Optional
from fastapi import Header, HTTPException, Request
from starlette.status import HTTP_401_UNAUTHORIZED


async def api_key_auth(request: Request, authorization: Optional[str] = Header(None)) -> None:
    """Validate `Authorization: Bearer <API_KEY>` header.

    Raises HTTPException(401) if the header is missing, malformed, or invalid.
    """
    settings = getattr(request.app.state, "settings", None)
    if settings is None:
        raise HTTPException(status_code=HTTP_401_UNAUTHORIZED, detail="Application not initialized")

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=HTTP_401_UNAUTHORIZED, detail="Missing or malformed Authorization header")

    token = authorization.split(" ", 1)[1]
    if token != settings.api_key:
        raise HTTPException(status_code=HTTP_401_UNAUTHORIZED, detail="Invalid API key")

    return None

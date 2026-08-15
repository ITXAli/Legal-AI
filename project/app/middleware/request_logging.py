"""Request logging middleware.

Logs method, path, status and latency for every request using structured logs.
"""
from __future__ import annotations

import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


logger = logging.getLogger("app.request")


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Middleware that logs basic request/response metrics."""

    async def dispatch(self, request: Request, call_next) -> Response:  # type: ignore[override]
        start = time.time()
        try:
            response = await call_next(request)
        except Exception:  # ensure we log exceptions too
            elapsed = time.time() - start
            logger.exception("request_error", extra={"method": request.method, "path": request.url.path, "latency_ms": int(elapsed * 1000)})
            raise

        elapsed = time.time() - start
        logger.info("request_complete", extra={"method": request.method, "path": request.url.path, "status_code": response.status_code, "latency_ms": int(elapsed * 1000)})
        return response

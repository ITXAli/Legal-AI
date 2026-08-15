"""FastAPI application instance and lifecycle events.

This module intentionally defers loading configuration until application
startup so tests can control the environment before the app initializes.
"""
from __future__ import annotations

import logging
from fastapi import FastAPI

from app.logging_config import configure_logging
from app.middleware.request_logging import RequestLoggingMiddleware
from app.routers import health, protected
from app.config import get_settings


logger = logging.getLogger(__name__)

app = FastAPI(title="Advocate AI - Infrastructure")


@app.on_event("startup")
async def startup_event() -> None:
    """Load settings and configure logging at startup."""
    settings = get_settings()
    configure_logging()
    app.state.settings = settings
    logger.info("startup_complete")


@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("shutdown")


# Add middleware
app.add_middleware(RequestLoggingMiddleware)

# Register routers
app.include_router(health.router, prefix="/health")
app.include_router(protected.router)

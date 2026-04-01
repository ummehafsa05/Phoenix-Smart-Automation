"""FastAPI application entrypoint."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from phoenix_intelligence.app.api.v1 import automation, health, locators, test_cases
from phoenix_intelligence.app.core.config import settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(title="Phoenix Intelligence", version=settings.app_version)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(test_cases.router, prefix="/api/v1/test-cases", tags=["test-cases"])
    app.include_router(automation.router, prefix="/api/v1/automation", tags=["automation"])
    app.include_router(locators.router, prefix="/api/v1/locators", tags=["locators"])

    return app


app = create_app()

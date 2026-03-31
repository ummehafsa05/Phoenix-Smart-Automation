"""Locator endpoints."""

from __future__ import annotations

from fastapi import APIRouter

from shared.schemas import Locator

router = APIRouter()


@router.get("/", response_model=list[Locator])
async def list_locators() -> list[Locator]:
    """Return an empty locator list placeholder."""
    return []

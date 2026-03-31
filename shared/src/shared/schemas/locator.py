"""Locator schema."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class Locator(BaseModel):
    """Represents a UI locator."""

    id: str
    name: str
    strategy: str
    value: str
    alternates: Optional[List[str]] = Field(default=None)

"""Page object schema."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field

from shared.schemas.locator import Locator


class PageObject(BaseModel):
    """Represents a page object with locators."""

    id: str
    name: str
    url: Optional[str] = None
    locators: List[Locator] = Field(default_factory=list)

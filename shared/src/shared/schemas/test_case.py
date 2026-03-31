"""Test case and automation script schemas."""

from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field


class TestCase(BaseModel):
    """Represents a single test case."""

    id: str
    title: str
    description: str = ""
    steps: List[str] = Field(default_factory=list)
    expected_result: str
    type: str
    priority: str = "medium"


class AutomationScript(BaseModel):
    """Represents generated automation script content."""

    filename: str
    content: str

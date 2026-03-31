"""API request/response schemas for generation endpoints."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field

from shared.schemas.page_object import PageObject
from shared.schemas.test_case import AutomationScript, TestCase


class GenerateTestCasesRequest(BaseModel):
    """Request payload to generate test cases."""

    feature: str
    context: Optional[str] = None


class GenerateTestCasesResponse(BaseModel):
    """Response payload containing generated test cases."""

    test_cases: List[TestCase] = Field(default_factory=list)


class GenerateAutomationRequest(BaseModel):
    """Request payload to generate automation scripts."""

    test_cases: List[TestCase] = Field(default_factory=list)
    page_objects: List[PageObject] = Field(default_factory=list)


class GenerateAutomationResponse(BaseModel):
    """Response payload containing generated automation scripts."""

    scripts: List[AutomationScript] = Field(default_factory=list)

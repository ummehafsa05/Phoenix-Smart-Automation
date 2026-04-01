"""Shared models and utilities package."""

from shared.schemas.api_contracts import (
    GenerateAutomationRequest,
    GenerateAutomationResponse,
    GenerateTestCasesRequest,
    GenerateTestCasesResponse,
)
from shared.schemas.locator import Locator
from shared.schemas.page_object import PageObject
from shared.schemas.test_case import AutomationScript, TestCase

__all__ = [
    "AutomationScript",
    "GenerateAutomationRequest",
    "GenerateAutomationResponse",
    "GenerateTestCasesRequest",
    "GenerateTestCasesResponse",
    "Locator",
    "PageObject",
    "TestCase",
]

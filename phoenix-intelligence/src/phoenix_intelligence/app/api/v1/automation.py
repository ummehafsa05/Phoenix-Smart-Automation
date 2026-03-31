"""Automation generation endpoints."""

from __future__ import annotations

from fastapi import APIRouter

from shared.schemas import AutomationScript, GenerateAutomationRequest, GenerateAutomationResponse

router = APIRouter()


@router.post("/generate", response_model=GenerateAutomationResponse)
async def generate_automation(payload: GenerateAutomationRequest) -> GenerateAutomationResponse:
    """Generate automation scripts from test cases."""
    _ = payload
    script = AutomationScript(filename="script.py", content="# placeholder automation script")
    return GenerateAutomationResponse(scripts=[script])

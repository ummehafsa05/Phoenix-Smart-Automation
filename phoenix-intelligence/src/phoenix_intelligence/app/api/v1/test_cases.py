"""Test case generation endpoints."""

from __future__ import annotations

from fastapi import APIRouter

from shared.schemas import GenerateTestCasesRequest, GenerateTestCasesResponse, TestCase

router = APIRouter()


@router.post("/generate", response_model=GenerateTestCasesResponse)
async def generate_test_cases(payload: GenerateTestCasesRequest) -> GenerateTestCasesResponse:
    """Generate test cases for a feature."""
    test_case = TestCase(
        id="tc-001",
        title=f"Validate {payload.feature}",
        description="Generated placeholder test case.",
        steps=["Open app", "Perform action", "Verify result"],
        expected_result="Action succeeds",
        type="functional",
        priority="medium",
    )
    return GenerateTestCasesResponse(test_cases=[test_case])

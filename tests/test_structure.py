"""Architecture validation tests."""

from __future__ import annotations

from pathlib import Path

from click.testing import CliRunner
from fastapi import FastAPI


def test_core_does_not_import_intelligence() -> None:
    """Ensure phoenix-core does not import phoenix-intelligence."""
    core_src = Path(__file__).resolve().parents[1] / "phoenix-core" / "src"
    offenders: list[Path] = []

    for path in core_src.rglob("*.py"):
        if "phoenix_intelligence" in path.read_text(encoding="utf-8"):
            offenders.append(path)

    assert offenders == []


def test_shared_importable_by_core_and_intelligence() -> None:
    """Ensure shared can be imported by core and intelligence."""
    from shared.schemas import TestCase
    from phoenix_core import PhoenixClient
    from phoenix_intelligence.app.main import app

    _ = TestCase(
        id="tc-000",
        title="Smoke",
        description="",
        steps=[],
        expected_result="ok",
        type="smoke",
        priority="low",
    )
    _ = PhoenixClient()
    _ = app


def test_cli_help_runs() -> None:
    """Ensure CLI --help works."""
    from phoenix_core.cli.main import cli

    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0


def test_fastapi_app_starts() -> None:
    """Ensure FastAPI app can be imported."""
    from phoenix_intelligence.app.main import app

    assert isinstance(app, FastAPI)

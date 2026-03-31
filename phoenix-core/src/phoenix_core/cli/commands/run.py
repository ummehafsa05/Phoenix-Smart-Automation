"""Run Phoenix automation locally."""

from __future__ import annotations

import click
from rich.console import Console

from phoenix_core.sdk.client import PhoenixClient

console = Console()


@click.command(help="Execute tests for a given suite.")
@click.argument("suite", required=False, default="default")
@click.option("--dry-run", is_flag=True, help="Print actions without executing.")
def run(suite: str, dry_run: bool) -> None:
    """Run a named test suite."""
    client = PhoenixClient()
    result = client.execute_tests()
    mode = "dry-run" if dry_run else "execute"
    console.print(f"[bold yellow]Run[/bold yellow] suite {suite} ({mode}) -> {result}")

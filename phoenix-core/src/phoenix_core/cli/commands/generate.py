"""Generate assets for Phoenix automation."""

from __future__ import annotations

import click
from rich.console import Console

from phoenix_core.sdk.client import PhoenixClient

console = Console()


@click.command(help="Generate automation artifacts.")
@click.argument("feature", required=True)
@click.option("--format", "output_format", default="json", show_default=True)
def generate(feature: str, output_format: str) -> None:
    """Generate test cases for a given feature."""
    client = PhoenixClient()
    result = client.generate_tests()
    console.print(
        f"[bold cyan]Generated[/bold cyan] tests for {feature} "
        f"(format: {output_format}) -> {result}"
    )

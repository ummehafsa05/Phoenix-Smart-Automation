"""Initialize a Phoenix project."""

from __future__ import annotations

import click
from rich.console import Console

from phoenix_core.utils.logger import get_logger

console = Console()
logger = get_logger(__name__)


@click.command(help="Initialize a new Phoenix project.")
@click.argument("name", required=False, default="phoenix-project")
@click.option("--template", default="default", show_default=True, help="Project template.")
def init(name: str, template: str) -> None:
    """Initialize a project with the given name."""
    logger.info("Initializing project %s with template %s", name, template)
    console.print(f"[bold green]Initialized[/bold green] {name} (template: {template})")

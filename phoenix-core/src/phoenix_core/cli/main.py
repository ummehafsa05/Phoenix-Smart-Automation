"""Phoenix CLI entrypoint."""

from __future__ import annotations

import click

from phoenix_core.cli.commands.generate import generate
from phoenix_core.cli.commands.init import init
from phoenix_core.cli.commands.run import run


@click.group(help="Phoenix Smart Automation CLI.")
def cli() -> None:
    """CLI root command."""


cli.add_command(init)
cli.add_command(generate)
cli.add_command(run)

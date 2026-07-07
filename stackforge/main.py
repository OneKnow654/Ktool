#!/usr/bin/env python3
"""
StackForge
Modern React Project Scaffolding Tool

Author: You
License: MIT
"""

from core.cli import StackForgeCLI
from rich.console import Console
from rich.traceback import install

install(show_locals=False)

console = Console()


def main() -> None:
    """Application entry point."""

    try:
        cli = StackForgeCLI()
        cli.run()

    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled by user.[/yellow]")

    except Exception as exc:
        console.print(f"\n[red]Unexpected Error:[/red] {exc}")


if __name__ == "__main__":
    main()

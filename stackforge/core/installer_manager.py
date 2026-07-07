from __future__ import annotations

from core.dependency import DependencyResolver
from core.registry import InstallerRegistry
from rich.console import Console
from rich.table import Table

console = Console()


class InstallerManager:
    def __init__(
        self,
        project,
        package_manager,
        filesystem,
        template_engine,
    ):

        self.project = project

        self.pm = package_manager

        self.fs = filesystem

        self.templates = template_engine

        self.registry = InstallerRegistry()

        self.registry.discover()

        self.installers = self.create_installers()

    # ----------------------------------

    def create_installers(self):

        instances = []

        for installer_class in self.registry.all():
            instance = installer_class(
                self.project,
                self.pm,
                self.fs,
                self.templates,
            )

            instances.append(instance)

        return instances

    # ----------------------------------

    def list(self):

        table = Table(title="Available Installers")

        table.add_column("Name", style="cyan")

        table.add_column("Category", style="green")

        table.add_column("Status")

        for installer in self.installers:
            status = "Available" if installer.supported() else "Not supported"

            table.add_row(
                installer.name,
                installer.category,
                status,
            )

        console.print(table)

    # ----------------------------------

    def get_supported(self):

        return [installer for installer in self.installers if installer.supported()]

    # ----------------------------------

    def run(
        self,
        selected,
    ):

        resolver = DependencyResolver(self.installers)

        ordered = resolver.resolve(selected)

        for installer in ordered:
            try:
                installer.run()

            except Exception as error:
                console.print(f"[red]{installer.name} failed:{error}[/red]")

from __future__ import annotations

import shutil

from rich.console import Console

console = Console()


class ProjectValidator:
    def __init__(self, project):

        self.project = project

    def check_node(self):

        if not shutil.which("node"):
            return False

        return True

    def check_package_manager(self):

        manager = self.project.package_manager

        return shutil.which(manager) is not None

    def validate(self):

        errors = []

        if not self.project.package_json_exists:
            errors.append("package.json not found")

        if not self.check_node():
            errors.append("Node.js not installed")

        if not self.check_package_manager():
            errors.append(f"{self.project.package_manager} not available")

        return errors

    def show(self):

        errors = self.validate()

        if errors:
            console.print("[red]Project validation failed[/red]")

            for error in errors:
                console.print(f" - {error}")

            return False

        console.print("[green]✔ Project validated[/green]")

        return True

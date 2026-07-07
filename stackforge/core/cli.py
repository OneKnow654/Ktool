import time

from core.filesystem import FileSystem
from core.installer_manager import InstallerManager
from core.menu import InstallerMenu
from core.package_manager import PackageManager
from core.project import ProjectDetector
from core.template_engine import TemplateEngine
from core.validator import ProjectValidator
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from utils.constants import APP_NAME, DEV, VERSION

console = Console()


class StackForgeCLI:
    def __init__(self):
        self.console = console

    def banner(self):
        banner = f"[bold cyan]{APP_NAME}[/bold cyan]\n[white]React Project Scaffolding Engine[/white]\n\n[yellow]{VERSION}[/yellow]  •  [magenta]by {DEV}[/magenta]"

        with Progress(
            SpinnerColumn(),
            TextColumn("[cyan]Initializing StackForge..."),
        ) as progress:
            task = progress.add_task("", total=None)
            time.sleep(2)

        self.console.print(
            Panel(
                Align.center(banner),
                border_style="cyan",
                expand=False,
                padding=(1, 4),
            )
        )

    def show_project(self, info):

        table = Table(title="Detected Project")

        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Name", info.name or "-")
        table.add_row("Framework", info.framework)
        table.add_row("Language", info.language)
        table.add_row("Package Manager", info.package_manager)
        table.add_row("Tailwind", str(info.tailwind))

        if info.tailwind:
            table.add_row("Tailwind Version", info.tailwind_version)

        self.console.print(table)

    def run(self):

        self.banner()

        detector = ProjectDetector()
        project = detector.detect()
        validator = ProjectValidator(project)

        if not validator.show():
            return

        pm = PackageManager(
            project.root,
            project.package_manager,
        )

        fs = FileSystem(project.root)

        templates = TemplateEngine(project.root)

        manager = InstallerManager(
            project,
            pm,
            fs,
            templates,
        )

        menu = InstallerMenu(manager.get_supported())

        selected = menu.select()

        if selected:
            manager.run(selected)

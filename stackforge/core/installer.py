from __future__ import annotations

from abc import ABC, abstractmethod

from core.package_manager import PackageManager
from core.project import ProjectInfo


class BaseInstaller(ABC):
    """
    Base class for every installer.
    """

    name = "Unknown"

    description = ""

    category = "General"

    # Dependency system
    requires = []

    runtime_dependencies = []

    dev_dependencies = []

    def __init__(
        self,
        project: ProjectInfo,
        package_manager: PackageManager,
        filesystem=None,
        template_engine=None,
    ):

        self.project = project
        self.pm = package_manager
        self.fs = filesystem
        self.templates = template_engine

    # -----------------------------------

    @abstractmethod
    def supported(self) -> bool:
        """
        Can this installer run
        on current project?
        """

    # -----------------------------------

    @abstractmethod
    def already_installed(self) -> bool:
        """
        Check package.json
        """

    # -----------------------------------

    @abstractmethod
    def configure(self):
        """
        Modify configs
        """

    # -----------------------------------

    @abstractmethod
    def scaffold(self):
        """
        Create folders/files
        """

    # -----------------------------------

    def install(self):

        if self.runtime_dependencies:
            self.pm.install(self.runtime_dependencies)

        if self.dev_dependencies:
            self.pm.install_dev(self.dev_dependencies)

    # -----------------------------------

    def run(self):

        if not self.supported():
            print(f"{self.name} not supported.")

            return

        if self.already_installed():
            print(f"{self.name} already installed.")

            return

        print(f"Installing {self.name}...")

        self.install()

        self.configure()

        self.scaffold()

        print(f"{self.name} completed.")

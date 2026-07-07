from __future__ import annotations

import importlib
import inspect
import pkgutil

import installers
from core.installer import BaseInstaller


class InstallerRegistry:
    def __init__(self):

        self.installers = []

    def discover(self):

        for _, module_name, _ in pkgutil.iter_modules(installers.__path__):
            module = importlib.import_module(f"installers.{module_name}")

            for _, obj in inspect.getmembers(
                module,
                inspect.isclass,
            ):
                if issubclass(obj, BaseInstaller) and obj is not BaseInstaller:
                    self.installers.append(obj)
        self.installers.sort(key=lambda x: x.priority)

    def all(self):

        return self.installers

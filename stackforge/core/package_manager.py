from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import List

from rich.console import Console

console = Console()


class PackageManager:
    def __init__(self, root: Path, manager: str):

        self.root = root
        self.manager = manager.lower()

    # -------------------------
    # Check if executable exists
    # -------------------------

    def exists(self) -> bool:

        return shutil.which(self.manager) is not None

    # -------------------------
    # Run command
    # -------------------------

    def run(self, command: List[str]) -> bool:

        try:
            subprocess.run(
                command,
                cwd=self.root,
                check=True,
            )

            return True

        except subprocess.CalledProcessError:
            return False

    # -------------------------
    # Install dependencies
    # -------------------------

    def install(self, packages: List[str]):

        if not packages:
            return True

        if self.manager == "npm":
            cmd = ["npm", "install"] + packages

        elif self.manager == "pnpm":
            cmd = ["pnpm", "add"] + packages

        elif self.manager == "yarn":
            cmd = ["yarn", "add"] + packages

        elif self.manager == "bun":
            cmd = ["bun", "add"] + packages

        else:
            raise RuntimeError("Unsupported package manager")

        console.print(f"[cyan]Installing:[/cyan] {' '.join(packages)}")

        return self.run(cmd)

    # -------------------------
    # Install dev dependencies
    # -------------------------

    def install_dev(self, packages: List[str]):

        if not packages:
            return True

        if self.manager == "npm":
            cmd = ["npm", "install", "-D"] + packages

        elif self.manager == "pnpm":
            cmd = ["pnpm", "add", "-D"] + packages

        elif self.manager == "yarn":
            cmd = ["yarn", "add", "-D"] + packages

        elif self.manager == "bun":
            cmd = ["bun", "add", "-d"] + packages

        else:
            raise RuntimeError("Unsupported package manager")

        console.print(f"[cyan]Installing dev:[/cyan] {' '.join(packages)}")

        return self.run(cmd)

    # -------------------------
    # Execute package command
    # -------------------------

    def exec(self, package: str, args: List[str]):

        if self.manager == "npm":
            cmd = ["npx", package] + args

        elif self.manager == "pnpm":
            cmd = ["pnpm", "dlx", package] + args

        elif self.manager == "yarn":
            cmd = ["yarn", "dlx", package] + args

        elif self.manager == "bun":
            cmd = ["bunx", package] + args

        else:
            raise RuntimeError("Unsupported package manager")

        return self.run(cmd)

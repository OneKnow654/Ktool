from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class ProjectInfo:
    root: Path

    name: str = ""
    framework: str = "Unknown"

    language: str = "JavaScript"

    package_manager: str = "npm"

    node_modules: bool = False

    vite: bool = False
    react: bool = False
    nextjs: bool = False
    astro: bool = False
    vue: bool = False
    svelte: bool = False

    tailwind: bool = False
    tailwind_version: Optional[str] = None

    dependencies: Dict[str, str] = field(default_factory=dict)
    dev_dependencies: Dict[str, str] = field(default_factory=dict)

    package_json_exists: bool = False
    tsconfig_exists: bool = False

    def has_package(self, package: str) -> bool:
        return package in self.dependencies or package in self.dev_dependencies


class ProjectDetector:
    def __init__(self, root: Optional[Path] = None):

        self.root = root or Path.cwd()

    def detect(self) -> ProjectInfo:

        info = ProjectInfo(root=self.root)

        package_json = self.root / "package.json"

        if package_json.exists():
            info.package_json_exists = True

            data = json.loads(package_json.read_text(encoding="utf-8"))

            info.name = data.get("name", "")

            deps = data.get("dependencies", {})
            dev = data.get("devDependencies", {})

            info.dependencies = deps
            info.dev_dependencies = dev

            all_packages = {**deps, **dev}

            info.react = "react" in all_packages
            info.nextjs = "next" in all_packages
            info.vite = "vite" in all_packages
            info.astro = "astro" in all_packages
            info.vue = "vue" in all_packages
            info.svelte = "svelte" in all_packages

            if info.nextjs:
                info.framework = "Next.js"

            elif info.react and info.vite:
                info.framework = "React + Vite"

            elif info.react:
                info.framework = "React"

            elif info.astro:
                info.framework = "Astro"

            elif info.vue:
                info.framework = "Vue"

            elif info.svelte:
                info.framework = "Svelte"

            if "tailwindcss" in all_packages:
                info.tailwind = True
                info.tailwind_version = all_packages["tailwindcss"]

        if (self.root / "tsconfig.json").exists():
            info.tsconfig_exists = True
            info.language = "TypeScript"

        if (self.root / "node_modules").exists():
            info.node_modules = True

        info.package_manager = self.detect_package_manager()

        return info

    class Project:
        def __init__(self):
            self.root = None
            self.name = ""
            self.framework = ""
            self.language = ""
            self.package_manager = "npm"
            self.package_json = {}
            self.tailwind = False
            self.tailwind_version = None

        def has_package(self, package: str) -> bool:

            dependencies = self.package_json.get("dependencies", {})

            dev_dependencies = self.package_json.get("devDependencies", {})

            return package in dependencies or package in dev_dependencies

    def detect_package_manager(self) -> str:

        if (self.root / "pnpm-lock.yaml").exists():
            return "pnpm"

        if (self.root / "bun.lockb").exists():
            return "bun"

        if (self.root / "yarn.lock").exists():
            return "yarn"

        return "npm"

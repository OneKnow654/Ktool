from pathlib import Path

from core.installer import BaseInstaller
from core.patches.imports import AddImportPatch
from core.patches.vite import VitePluginPatch


class TailwindInstaller(BaseInstaller):
    id = "tailwind"

    name = "Tailwind CSS"

    category = "Styling"

    description = "Install and configure Tailwind CSS"

    priority = 10

    def __init__(
        self,
        project,
        package_manager,
        filesystem,
        template_engine,
    ):

        super().__init__(
            project,
            package_manager,
        )

        self.fs = filesystem
        self.templates = template_engine

    # ---------------------------------

    def supported(self):

        return True  # self.project.react or self.project.vite

    # ---------------------------------

    def already_installed(self):

        return self.project.tailwind

    # ---------------------------------

    def detect_version(self):

        version = self.project.tailwind_version

        if not version:
            return None

        if version.startswith("^4"):
            return 4

        if version.startswith("4"):
            return 4

        return 3

    # ---------------------------------

    def install(self):

        version = self.detect_version()

        if version == 4:
            self.pm.install_dev(
                [
                    "tailwindcss",
                    "@tailwindcss/vite",
                ]
            )

    # ---------------------------------

    def configure(self):

        version = self.detect_version()

        if version:
            if version == 4:
                self.setup_v4()

            else:
                self.setup_v3()

    # ---------------------------------

    def setup_v4(self):

        vite_files = [
            "vite.config.ts",
            "vite.config.js",
        ]

        for file in vite_files:
            path = self.project.root / file

            if path.exists():
                patch = VitePluginPatch(
                    path,
                    ("import tailwindcss from '@tailwindcss/vite';"),
                    "tailwindcss()",
                )

                patch.apply()

                break

        css_files = [
            "src/index.css",
            "src/main.css",
            "src/styles/global.css",
        ]

        css = None

        for file in css_files:
            path = self.project.root / file

            if path.exists():
                css = path
                break

        if css:
            content = css.read_text(encoding="utf8")

            if '@import "tailwindcss";' not in content:
                css.write_text(
                    '@import "tailwindcss";\n\n' + content,
                    encoding="utf8",
                )

    # ---------------------------------

    def setup_v3(self):

        self.templates.write(
            "tailwind/v3/tailwind.config.js",
            "tailwind.config.js",
        )

        self.templates.write(
            "tailwind/v3/postcss.config.js",
            "postcss.config.js",
        )

    # ---------------------------------

    def scaffold(self):

        self.fs.mkdir("src/styles")

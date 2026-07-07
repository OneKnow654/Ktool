from core.installer import BaseInstaller


class LucideInstaller(BaseInstaller):
    id = "lucide"

    name = "Lucide React"

    category = "Icons"

    description = "Beautiful SVG icon library"

    priority = 15

    runtime_dependencies = ["lucide-react"]

    requires = []

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("lucide-react")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

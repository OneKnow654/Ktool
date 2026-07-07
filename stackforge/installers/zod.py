from core.installer import BaseInstaller


class ZodInstaller(BaseInstaller):
    id = "zod"

    name = "Zod"

    category = "Validation"

    description = "TypeScript-first schema validation"

    priority = 15

    runtime_dependencies = ["zod"]

    requires = []

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("zod")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

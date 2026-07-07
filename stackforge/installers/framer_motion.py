from core.installer import BaseInstaller


class FramerMotionInstaller(BaseInstaller):
    id = "framer-motion"

    name = "Framer Motion"

    category = "Animation"

    description = "Production-ready animation library"

    priority = 20

    requires = []

    runtime_dependencies = ["framer-motion"]

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("framer-motion")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

from core.installer import BaseInstaller


class GSAPInstaller(BaseInstaller):
    id = "gsap"

    name = "GSAP"

    category = "Animation"

    description = "GreenSock Animation Platform"

    priority = 20

    runtime_dependencies = ["gsap"]

    requires = []

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("gsap")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

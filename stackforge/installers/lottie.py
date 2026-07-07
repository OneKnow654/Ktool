from core.installer import BaseInstaller


class LottieInstaller(BaseInstaller):
    id = "lottie"

    name = "Lottie React"

    category = "Animation"

    description = "Render Lottie animations"

    priority = 20

    runtime_dependencies = ["lottie-react"]

    requires = []

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("lottie-react")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

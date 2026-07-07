from core.installer import BaseInstaller


class AnimeInstaller(BaseInstaller):
    id = "animejs"

    name = "Anime.js"

    category = "Animation"

    description = "Lightweight animation engine"

    priority = 20

    runtime_dependencies = ["animejs"]

    requires = []

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package("animejs")

    def scaffold(self):
        return super().scaffold()

    def configure(self):
        return super().configure()

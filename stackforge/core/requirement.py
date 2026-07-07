class RequirementChecker:
    def __init__(self, project):

        self.project = project

    def package_exists(self, package):

        packages = self.project.package_json.get("dependencies", {})

        dev = self.project.package_json.get("devDependencies", {})

        return package in packages or package in dev

    def installer_exists(self, installer_id, installed_installers):

        return installer_id in installed_installers

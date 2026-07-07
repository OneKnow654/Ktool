from .json_editor import JsonEditor


class PackageJsonEditor(JsonEditor):
    def add_dependency(
        self,
        package,
        version="latest",
    ):

        data = self.load()

        deps = data.setdefault("dependencies", {})

        deps.setdefault(
            package,
            version,
        )

        self.save(data)

    def add_dev_dependency(
        self,
        package,
        version="latest",
    ):

        data = self.load()

        deps = data.setdefault("devDependencies", {})

        deps.setdefault(
            package,
            version,
        )

        self.save(data)

    def add_script(
        self,
        name,
        command,
    ):

        data = self.load()

        scripts = data.setdefault("scripts", {})

        scripts[name] = command

        self.save(data)

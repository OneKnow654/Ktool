class DependencyResolver:
    def __init__(
        self,
        installers,
        requirement_checker=None,
    ):

        self.installers = installers

        self.requirement_checker = requirement_checker

        self.map = {installer.id: installer for installer in installers}

        self.result = []

        self.visited = set()

    def resolve(self, selected):

        self.result = []

        self.visited = set()

        for installer in selected:
            self.visit(installer)

        return self.result

    def visit(self, installer):

        # Prevent duplicate execution
        if installer.id in self.visited:
            return

        self.visited.add(installer.id)

        # Check dependencies first
        for dependency_id in installer.requires:
            dependency = self.map.get(dependency_id)

            if dependency:
                self.visit(dependency)

        # Install current library after requirements
        self.result.append(installer)

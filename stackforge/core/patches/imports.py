from .base import BasePatch


class AddImportPatch(BasePatch):
    def __init__(
        self,
        file,
        import_statement,
    ):

        super().__init__(file)

        self.import_statement = import_statement

    def apply(self):

        content = self.read()

        if self.import_statement in content:
            return False

        content = self.import_statement + "\n" + content

        self.write(content)

        return True

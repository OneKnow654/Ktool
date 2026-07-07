from .base import BasePatch


class ReactProviderPatch(BasePatch):
    def __init__(
        self,
        file,
        import_line,
        wrapper,
    ):

        super().__init__(file)

        self.import_line = import_line
        self.wrapper = wrapper

    def apply(self):

        content = self.read()

        if self.import_line not in content:
            content = self.import_line + "\n" + content

        if self.wrapper not in content:
            content += "\n" + self.wrapper

        self.write(content)

        return True

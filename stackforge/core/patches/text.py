from .base import BasePatch


class AppendTextPatch(BasePatch):
    def __init__(
        self,
        file,
        text,
    ):

        super().__init__(file)

        self.text = text

    def apply(self):

        content = self.read()

        if self.text in content:
            return False

        content += "\n" + self.text

        self.write(content)

        return True

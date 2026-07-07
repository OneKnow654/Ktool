from pathlib import Path


class BasePatch:
    def __init__(self, file: Path):

        self.file = file

    def exists(self):

        return self.file.exists()

    def read(self):

        if not self.exists():
            return ""

        return self.file.read_text(encoding="utf-8")

    def write(self, content):

        self.file.write_text(content, encoding="utf-8")

    def apply(self):

        raise NotImplementedError

from pathlib import Path


class BaseEditor:
    def __init__(self, file: Path):

        self.file = file

    def exists(self):

        return self.file.exists()

    def read(self):

        return self.file.read_text(encoding="utf-8")

    def write(self, content):

        self.file.write_text(content, encoding="utf-8")

    def backup(self):

        backup = self.file.with_suffix(self.file.suffix + ".bak")

        backup.write_text(self.read(), encoding="utf-8")

        return backup

from pathlib import Path


class FileSystem:
    def __init__(self, root: Path):

        self.root = root

    def mkdir(self, path: str):

        directory = self.root / path

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    def write(self, path: str, content: str):

        file = self.root / path

        file.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        file.write_text(
            content,
            encoding="utf-8",
        )

    def exists(self, path: str):

        return (self.root / path).exists()

    def read(self, path: str):

        return (self.root / path).read_text(encoding="utf-8")

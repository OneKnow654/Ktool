from pathlib import Path


class TemplateEngine:
    """
    Handles loading and writing project templates.
    """

    def __init__(self, project_root: Path):

        self.project_root = project_root

        self.template_root = Path(__file__).parent.parent / "templates"

    def exists(self, template_path: str) -> bool:

        return (self.template_root / template_path).exists()

    def read(self, template_path: str) -> str:

        path = self.template_root / template_path

        if not path.exists():
            raise FileNotFoundError(f"Template missing: {template_path}")

        return path.read_text(encoding="utf-8")

    def render(
        self,
        template_path: str,
        variables: dict | None = None,
    ):

        variables = variables or {}

        content = self.read(template_path)

        for key, value in variables.items():
            content = content.replace(
                f"{{{{{key}}}}}",
                str(value),
            )

        return content

    def write(
        self,
        template_path: str,
        destination: str,
        variables: dict | None = None,
    ):

        content = self.render(
            template_path,
            variables,
        )

        output = self.project_root / destination

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output.write_text(
            content,
            encoding="utf-8",
        )

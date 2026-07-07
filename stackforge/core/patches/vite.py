from .base import BasePatch


class VitePluginPatch(BasePatch):
    def __init__(
        self,
        file,
        import_line,
        plugin_name,
    ):

        super().__init__(file)

        self.import_line = import_line
        self.plugin_name = plugin_name

    def apply(self):

        content = self.read()

        changed = False

        if self.import_line not in content:
            content = self.import_line + "\n" + content

            changed = True

        if self.plugin_name not in content:
            content = content.replace(
                "plugins: [", f"plugins: [\n    {self.plugin_name},"
            )

            changed = True

        if changed:
            self.write(content)

        return changed

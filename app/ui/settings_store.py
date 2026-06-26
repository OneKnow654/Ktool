from PySide6.QtCore import QSettings


class SettingsStore:
    SHOW_VARIANT = "ui/show_variant"
    THEME = "ui/theme"

    def __init__(self):
        self._settings = QSettings("PAM", "PAMSystem")

    def show_variant(self) -> bool:
        return self._settings.value(self.SHOW_VARIANT, False, type=bool)

    def set_show_variant(self, enabled: bool):
        self._settings.setValue(self.SHOW_VARIANT, enabled)

    def theme(self) -> str:
        from app.ui.themes import DEFAULT_THEME

        return self._settings.value(self.THEME, DEFAULT_THEME, type=str)

    def set_theme(self, theme_name: str):
        self._settings.setValue(self.THEME, theme_name)

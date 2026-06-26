"""PAM UI themes — QSS stylesheets applied application-wide."""

THEMES: dict[str, str] = {
    "Dark": """
        QWidget {
            background-color: #1e1e1e;
            color: #e0e0e0;
            font-family: Segoe UI, sans-serif;
            font-size: 13px;
        }
        QMainWindow, QDialog {
            background-color: #1e1e1e;
        }
        QLineEdit, QComboBox, QSpinBox, QListWidget, QTreeWidget, QTextEdit {
            background-color: #2d2d2d;
            color: #e0e0e0;
            border: 1px solid #404040;
            border-radius: 4px;
            padding: 4px 6px;
            selection-background-color: #0078d4;
        }
        QComboBox::drop-down, QComboBox QAbstractItemView {
            background-color: #2d2d2d;
            color: #e0e0e0;
            border: 1px solid #404040;
        }
        QPushButton {
            background-color: #0078d4;
            color: #ffffff;
            border: none;
            border-radius: 4px;
            padding: 6px 14px;
            font-weight: 500;
        }
        QPushButton:hover { background-color: #1084d8; }
        QPushButton:pressed { background-color: #006cbd; }
        QPushButton:disabled {
            background-color: #404040;
            color: #888888;
        }
        QGroupBox {
            border: 1px solid #404040;
            border-radius: 6px;
            margin-top: 10px;
            padding-top: 8px;
            font-weight: bold;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 4px;
        }
        QTabWidget::pane {
            border: 1px solid #404040;
            border-radius: 4px;
            background-color: #1e1e1e;
        }
        QTabBar::tab {
            background-color: #2d2d2d;
            color: #aaaaaa;
            border: 1px solid #404040;
            padding: 6px 14px;
            margin-right: 2px;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
        }
        QTabBar::tab:selected {
            background-color: #1e1e1e;
            color: #ffffff;
            border-bottom-color: #1e1e1e;
        }
        QTreeWidget, QListWidget {
            outline: none;
            alternate-background-color: #252525;
        }
        QTreeWidget::item:selected, QListWidget::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        QTreeWidget::item:hover, QListWidget::item:hover {
            background-color: #333333;
        }
        QScrollBar:vertical, QScrollBar:horizontal {
            background: #2d2d2d;
            width: 10px;
            height: 10px;
        }
        QScrollBar::handle {
            background: #555555;
            border-radius: 4px;
            min-height: 20px;
        }
        QScrollBar::handle:hover { background: #666666; }
        QSplitter::handle { background-color: #404040; }
        QCheckBox { spacing: 6px; }
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #555555;
            border-radius: 3px;
            background: #2d2d2d;
        }
        QCheckBox::indicator:checked {
            background: #0078d4;
            border-color: #0078d4;
        }
        QLabel#infoInline { color: #cccccc; }
    """,
    "Light": """
        QWidget {
            background-color: #f5f5f5;
            color: #1a1a1a;
            font-family: Segoe UI, sans-serif;
            font-size: 13px;
        }
        QMainWindow, QDialog {
            background-color: #f5f5f5;
        }
        QLineEdit, QComboBox, QSpinBox, QListWidget, QTreeWidget {
            background-color: #ffffff;
            color: #1a1a1a;
            border: 1px solid #cccccc;
            border-radius: 4px;
            padding: 4px 6px;
            selection-background-color: #0078d4;
        }
        QComboBox::drop-down, QComboBox QAbstractItemView {
            background-color: #ffffff;
            border: 1px solid #cccccc;
        }
        QPushButton {
            background-color: #0078d4;
            color: #ffffff;
            border: none;
            border-radius: 4px;
            padding: 6px 14px;
        }
        QPushButton:hover { background-color: #106ebe; }
        QPushButton:disabled {
            background-color: #cccccc;
            color: #888888;
        }
        QGroupBox {
            border: 1px solid #cccccc;
            border-radius: 6px;
            margin-top: 10px;
            padding-top: 8px;
            font-weight: bold;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 4px;
        }
        QTabWidget::pane {
            border: 1px solid #cccccc;
            border-radius: 4px;
            background-color: #f5f5f5;
        }
        QTabBar::tab {
            background-color: #e8e8e8;
            color: #555555;
            border: 1px solid #cccccc;
            padding: 6px 14px;
            margin-right: 2px;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
        }
        QTabBar::tab:selected {
            background-color: #f5f5f5;
            color: #1a1a1a;
        }
        QTreeWidget::item:selected, QListWidget::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        QSplitter::handle { background-color: #cccccc; }
        QLabel#infoInline { color: #444444; }
    """,
    "Midnight": """
        QWidget {
            background-color: #0f1419;
            color: #c9d1d9;
            font-family: Segoe UI, sans-serif;
            font-size: 13px;
        }
        QMainWindow, QDialog { background-color: #0f1419; }
        QLineEdit, QComboBox, QSpinBox, QListWidget, QTreeWidget {
            background-color: #161b22;
            color: #c9d1d9;
            border: 1px solid #30363d;
            border-radius: 4px;
            padding: 4px 6px;
            selection-background-color: #238636;
        }
        QComboBox::drop-down, QComboBox QAbstractItemView {
            background-color: #161b22;
            border: 1px solid #30363d;
        }
        QPushButton {
            background-color: #238636;
            color: #ffffff;
            border: none;
            border-radius: 4px;
            padding: 6px 14px;
        }
        QPushButton:hover { background-color: #2ea043; }
        QPushButton:disabled {
            background-color: #21262d;
            color: #484f58;
        }
        QGroupBox {
            border: 1px solid #30363d;
            border-radius: 6px;
            margin-top: 10px;
            padding-top: 8px;
            font-weight: bold;
            color: #58a6ff;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 4px;
        }
        QTabWidget::pane {
            border: 1px solid #30363d;
            background-color: #0f1419;
        }
        QTabBar::tab {
            background-color: #161b22;
            color: #8b949e;
            border: 1px solid #30363d;
            padding: 6px 14px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background-color: #0f1419;
            color: #58a6ff;
        }
        QTreeWidget::item:selected, QListWidget::item:selected {
            background-color: #238636;
            color: #ffffff;
        }
        QSplitter::handle { background-color: #30363d; }
        QLabel#infoInline { color: #8b949e; }
    """,
}

DEFAULT_THEME = "Dark"


def theme_names() -> list[str]:
    return list(THEMES.keys())


def apply_theme(app, theme_name: str) -> str:
    """Apply stylesheet to QApplication. Returns the theme actually applied."""
    name = theme_name if theme_name in THEMES else DEFAULT_THEME
    app.setStyleSheet(THEMES[name])
    return name

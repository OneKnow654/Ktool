"""PAM UI themes — QSS stylesheets applied application-wide."""

THEMES: dict[str, str] = {
    "Nebula Glass": """
    QWidget {
        background-color: #12121A;
        color: #E6E9F2;
        font-family: "Inter", "Segoe UI Variable", "Segoe UI", sans-serif;
        font-size: 13px;
    }

    QMainWindow, QDialog {
        background-color: #12121A;
    }

    QFrame {
        background-color: transparent;
    }

    QLineEdit,
    QComboBox,
    QSpinBox,
    QTextEdit,
    QPlainTextEdit,
    QListWidget,
    QTreeWidget {
        background-color: #1A1D29;
        color: #F3F4F8;
        border: 1px solid #353B52;
        border-radius: 8px;
        padding: 6px 10px;
        selection-background-color: #7C5CFF;
        selection-color: white;
    }

    QLineEdit:focus,
    QComboBox:focus,
    QSpinBox:focus,
    QTextEdit:focus,
    QTreeWidget:focus {
        border: 1px solid #56CCF2;
    }

    QComboBox::drop-down {
        border: none;
        width: 28px;
        background: transparent;
    }

    QComboBox QAbstractItemView {
        background-color: #1A1D29;
        border: 1px solid #353B52;
        selection-background-color: #7C5CFF;
        color: white;
    }

    QPushButton {
        background-color: #6C5CE7;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 18px;
        font-weight: 600;
    }

    QPushButton:hover {
        background-color: #7C6BFF;
    }

    QPushButton:pressed {
        background-color: #5845E0;
    }

    QPushButton:disabled {
        background-color: #2B2F3D;
        color: #7C8495;
    }

    QGroupBox {
        border: 1px solid #353B52;
        border-radius: 10px;
        margin-top: 14px;
        padding-top: 10px;
        color: #56CCF2;
        font-weight: 700;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        left: 12px;
        padding: 0 6px;
    }

    QTabWidget::pane {
        border: 1px solid #353B52;
        border-radius: 8px;
        background-color: #181B26;
    }

    QTabBar::tab {
        background-color: #222638;
        color: #9AA4B8;
        border: none;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        padding: 8px 18px;
        margin-right: 4px;
    }

    QTabBar::tab:selected {
        background-color: #6C5CE7;
        color: white;
    }

    QTabBar::tab:hover:!selected {
        background-color: #2E344A;
        color: white;
    }

    QTreeWidget,
    QListWidget {
        alternate-background-color: #171A25;
    }

    QTreeWidget::item,
    QListWidget::item {
        padding: 4px;
        border-radius: 4px;
    }

    QTreeWidget::item:selected,
    QListWidget::item:selected {
        background-color: #6C5CE7;
        color: white;
    }

    QHeaderView::section {
        background-color: #202433;
        color: #56CCF2;
        border: none;
        padding: 6px;
        font-weight: 600;
    }

    QScrollBar:vertical {
        background: #181B26;
        width: 10px;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical {
        background: #5B6478;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background: #7C5CFF;
    }

    QScrollBar::add-line,
    QScrollBar::sub-line {
        height: 0px;
    }

    QSplitter::handle {
        background-color: #353B52;
    }

    QMenu {
        background-color: #1A1D29;
        color: white;
        border: 1px solid #353B52;
    }

    QMenu::item:selected {
        background-color: #6C5CE7;
    }

    QToolTip {
        background-color: #202433;
        color: white;
        border: 1px solid #6C5CE7;
    }

    QStatusBar {
        background-color: #181B26;
        color: #9AA4B8;
    }

    QProgressBar {
        border: none;
        border-radius: 6px;
        background-color: #242939;
        text-align: center;
    }

    QProgressBar::chunk {
        background-color: #56CCF2;
        border-radius: 6px;
    }

    QCheckBox,
    QRadioButton {
        spacing: 8px;
    }

    QCheckBox::indicator,
    QRadioButton::indicator {
        width: 16px;
        height: 16px;
    }

    QCheckBox::indicator:checked,
    QRadioButton::indicator:checked {
        background-color: #6C5CE7;
        border: 1px solid #6C5CE7;
    }

    QLabel#infoInline {
        color: #9AA4B8;
        font-style: italic;
    }
    """,
    "Obsidian Ember": """
    QWidget {
        background: #14100D;
        color: #F5E8D3;
        font-family: "Aptos", "Trebuchet MS", sans-serif;
        font-size: 13px;
    }

    QMainWindow, QDialog {
        background: #14100D;
    }

    QLineEdit,
    QComboBox,
    QSpinBox,
    QListWidget,
    QTreeWidget {
        background: #1E1814;
        color: #F7F1E5;
        border: 1px solid #4D3427;
        border-radius: 12px;
        padding: 6px 10px;
        selection-background-color: #C86A29;
        selection-color: #FFFFFF;
    }

    QLineEdit:focus,
    QComboBox:focus,
    QSpinBox:focus,
    QTreeWidget:focus {
        border: 2px solid #F4A259;
    }

    QPushButton {
        background: #B84F24;
        color: white;
        border: none;
        border-radius: 14px;
        padding: 8px 20px;
        font-weight: bold;
    }

    QPushButton:hover {
        background: #D76A33;
    }

    QPushButton:pressed {
        background: #8E3819;
    }

    QPushButton:disabled {
        background: #3B2B22;
        color: #7A6B60;
    }

    QGroupBox {
        border: 2px solid #4D3427;
        border-radius: 16px;
        margin-top: 14px;
        padding-top: 10px;
        color: #F4A259;
        font-weight: bold;
    }

    QGroupBox::title {
        left: 14px;
        padding: 0 8px;
    }

    QTabWidget::pane {
        border: 2px solid #3A2C24;
        border-radius: 14px;
        background: #191410;
    }

    QTabBar::tab {
        background: #241C17;
        color: #B89D85;
        border-radius: 12px;
        padding: 8px 18px;
        margin-right: 6px;
    }

    QTabBar::tab:selected {
        background: #B84F24;
        color: white;
    }

    QTabBar::tab:hover {
        background: #51362B;
    }

    QTreeWidget::item,
    QListWidget::item {
        padding: 5px;
        border-radius: 8px;
    }

    QTreeWidget::item:selected,
    QListWidget::item:selected {
        background: #C86A29;
        color: white;
    }

    QHeaderView::section {
        background: #211914;
        color: #F4A259;
        border: none;
        padding: 7px;
        font-weight: bold;
    }

    QScrollBar:vertical {
        background: #1A1512;
        width: 11px;
    }

    QScrollBar::handle:vertical {
        background: #70432D;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background: #C86A29;
    }

    QScrollBar::add-line,
    QScrollBar::sub-line {
        height: 0px;
    }

    QMenu {
        background: #1B1512;
        color: #F5E8D3;
        border: 1px solid #4D3427;
    }

    QMenu::item:selected {
        background: #B84F24;
    }

    QProgressBar {
        background: #2B221C;
        border-radius: 8px;
        border: none;
    }

    QProgressBar::chunk {
        background: qlineargradient(
            x1:0, y1:0,
            x2:1, y2:0,
            stop:0 #F4A259,
            stop:1 #B84F24
        );
        border-radius: 8px;
    }

    QSplitter::handle {
        background: #3D2B21;
    }

    QLabel#infoInline {
        color: #B89D85;
    }
    """,
    "Dark": """
    QWidget {
        background-color: #17191D;
        color: #ECEFF4;
        font-family: "Inter";
        font-size: 13px;
    }

    QMainWindow, QDialog {
        background-color: #17191D;
    }

    QFrame {
        background: transparent;
    }

    QLineEdit,
    QTextEdit,
    QPlainTextEdit,
    QComboBox,
    QSpinBox,
    QListWidget,
    QTreeWidget {
        background: #23262D;
        color: #F6F8FA;
        border: 1px solid #343942;
        border-radius: 10px;
        padding: 7px 10px;
        selection-background-color: #16C784;
        selection-color: white;
    }

    QLineEdit:focus,
    QComboBox:focus,
    QSpinBox:focus,
    QTreeWidget:focus,
    QTextEdit:focus {
        border: 2px solid #16C784;
    }

    QPushButton {
        background: #16C784;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 8px 20px;
        font-weight: 600;
    }

    QPushButton:hover {
        background: #21D88F;
    }

    QPushButton:pressed {
        background: #10A76D;
    }

    QPushButton:disabled {
        background: #30343B;
        color: #7B818C;
    }

    QGroupBox {
        border: 1px solid #343942;
        border-radius: 12px;
        margin-top: 14px;
        padding-top: 12px;
        font-weight: bold;
        color: #16C784;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        left: 12px;
        padding: 0 6px;
    }

    QTabWidget::pane {
        border: 1px solid #343942;
        border-radius: 10px;
        background: #1D2026;
    }

    QTabBar::tab {
        background: #23262D;
        color: #9FA6B2;
        border-radius: 8px;
        padding: 8px 18px;
        margin-right: 4px;
    }

    QTabBar::tab:selected {
        background: #16C784;
        color: white;
    }

    QTabBar::tab:hover {
        background: #2C313A;
        color: white;
    }

    QHeaderView::section {
        background: #20242A;
        color: #16C784;
        border: none;
        padding: 7px;
        font-weight: 600;
    }

    QTreeWidget::item,
    QListWidget::item {
        padding: 5px;
        border-radius: 6px;
    }

    QTreeWidget::item:selected,
    QListWidget::item:selected {
        background: #16C784;
        color: white;
    }

    QMenu {
        background: #23262D;
        color: white;
        border: 1px solid #343942;
    }

    QMenu::item:selected {
        background: #16C784;
    }

    QToolTip {
        background: #23262D;
        color: white;
        border: 1px solid #16C784;
    }

    QProgressBar {
        background: #2A2E35;
        border: none;
        border-radius: 6px;
        text-align: center;
    }

    QProgressBar::chunk {
        background: #16C784;
        border-radius: 6px;
    }

    QScrollBar:vertical {
        background: #1B1D22;
        width: 10px;
    }

    QScrollBar::handle:vertical {
        background: #4B515D;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background: #16C784;
    }

    QScrollBar::add-line,
    QScrollBar::sub-line {
        height: 0px;
    }

    QSplitter::handle {
        background: #343942;
    }

    QLabel#infoInline {
        color: #9FA6B2;
    }
    """,
    "Phantom Terminal": """
    QWidget {
        background-color: #171A18;
        color: #E4E8E3;
        font-family: "IBM Plex Sans";
        font-size: 13px;
    }

    QMainWindow, QDialog {
        background-color: #171A18;
    }

    QFrame {
        background: transparent;
    }

    QLineEdit,
    QTextEdit,
    QPlainTextEdit,
    QComboBox,
    QSpinBox,
    QListWidget,
    QTreeWidget,
    QTableWidget {
        background: #202522;
        color: #E8ECE7;
        border: 1px solid #39423D;
        border-radius: 10px;
        padding: 7px 10px;
        selection-background-color: #355042;
        selection-color: #FFFFFF;
        gridline-color: #39423D;
    }

    QLineEdit:focus,
    QTextEdit:focus,
    QPlainTextEdit:focus,
    QComboBox:focus,
    QSpinBox:focus,
    QTreeWidget:focus,
    QTableWidget:focus {
        border: 2px solid #72A276;
    }

    QComboBox::drop-down {
        border: none;
        width: 26px;
        background: transparent;
    }

    QComboBox QAbstractItemView {
        background: #202522;
        color: #E8ECE7;
        border: 1px solid #39423D;
        selection-background-color: #355042;
    }

    QPushButton {
        background: #72A276;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 8px 18px;
        font-weight: 600;
    }

    QPushButton:hover {
        background: #83B987;
    }

    QPushButton:pressed {
        background: #628F68;
    }

    QPushButton:disabled {
        background: #2A2F2C;
        color: #6E7771;
    }

    QToolButton {
        background: #202522;
        color: #E4E8E3;
        border: 1px solid #39423D;
        border-radius: 8px;
        padding: 6px;
    }

    QToolButton:hover {
        background: #2B322E;
    }

    QToolButton:pressed {
        background: #355042;
    }

    QCheckBox,
    QRadioButton {
        color: #E4E8E3;
        spacing: 6px;
    }

    QCheckBox::indicator,
    QRadioButton::indicator {
        width: 16px;
        height: 16px;
    }

    QCheckBox::indicator:unchecked,
    QRadioButton::indicator:unchecked {
        background: #202522;
        border: 1px solid #39423D;
        border-radius: 4px;
    }

    QCheckBox::indicator:checked,
    QRadioButton::indicator:checked {
        background: #72A276;
        border: 1px solid #72A276;
    }

    QGroupBox {
        border: 1px solid #39423D;
        border-radius: 12px;
        margin-top: 14px;
        padding-top: 10px;
        color: #72A276;
        font-weight: 600;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        left: 12px;
        padding: 0 6px;
    }

    QTabWidget::pane {
        border: 1px solid #39423D;
        border-radius: 10px;
        background: #1C211E;
    }

    QTabBar::tab {
        background: #202522;
        color: #97A39B;
        border-radius: 8px;
        padding: 8px 18px;
        margin-right: 4px;
    }

    QTabBar::tab:selected {
        background: #355042;
        color: #E8ECE7;
    }

    QTabBar::tab:hover {
        background: #2B322E;
        color: white;
    }

    QHeaderView::section {
        background: #202522;
        color: #72A276;
        border: none;
        border-bottom: 1px solid #39423D;
        padding: 7px;
        font-weight: 600;
    }

    QTreeWidget,
    QTableWidget {
        alternate-background-color: #1B1F1D;
    }

    QTreeWidget::item,
    QListWidget::item,
    QTableWidget::item {
        padding: 5px;
    }

    QTreeWidget::item:selected,
    QListWidget::item:selected,
    QTableWidget::item:selected {
        background: #355042;
        color: white;
    }

    QMenu {
        background: #202522;
        color: #E4E8E3;
        border: 1px solid #39423D;
    }

    QMenu::item {
        padding: 6px 22px;
    }

    QMenu::item:selected {
        background: #355042;
    }

    QMenuBar {
        background: #171A18;
        color: #E4E8E3;
    }

    QMenuBar::item {
        padding: 6px 12px;
    }

    QMenuBar::item:selected {
        background: #2B322E;
    }

    QStatusBar {
        background: #1C211E;
        color: #97A39B;
    }

    QToolTip {
        background: #202522;
        color: #E4E8E3;
        border: 1px solid #72A276;
        padding: 4px;
    }

    QProgressBar {
        background: #2A2F2C;
        border: none;
        border-radius: 6px;
        text-align: center;
    }

    QProgressBar::chunk {
        background: #72A276;
        border-radius: 6px;
    }

    QScrollBar:vertical {
        background: #171A18;
        width: 10px;
        margin: 2px;
    }

    QScrollBar::handle:vertical {
        background: #4A5550;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background: #72A276;
    }

    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {
        height: 0px;
    }

    QScrollBar:horizontal {
        background: #171A18;
        height: 10px;
    }

    QScrollBar::handle:horizontal {
        background: #4A5550;
        border-radius: 5px;
    }

    QScrollBar::handle:horizontal:hover {
        background: #72A276;
    }

    QScrollBar::add-line:horizontal,
    QScrollBar::sub-line:horizontal {
        width: 0px;
    }

    QSplitter::handle {
        background: #39423D;
    }

    QSlider::groove:horizontal {
        background: #39423D;
        height: 4px;
        border-radius: 2px;
    }

    QSlider::handle:horizontal {
        background: #72A276;
        width: 14px;
        margin: -5px 0;
        border-radius: 7px;
    }

    QLabel#infoInline {
        color: #97A39B;
    }
    """,
    "Matte Slate + Copper": """
    QWidget {
        background-color: #191817;
        color: #EEEAE4;
        font-family: "Space Grotesk", "IBM Plex Sans", "Inter", sans-serif;
        font-size: 13px;
    }

    QMainWindow, QDialog {
        background-color: #191817;
    }

    QFrame {
        background: transparent;
    }

    /* INPUTS */
    QLineEdit,
    QTextEdit,
    QPlainTextEdit,
    QComboBox,
    QSpinBox,
    QListWidget,
    QTreeWidget,
    QTableWidget {
        background-color: #232120;
        color: #F2EDE7;
        border: 1px solid #3C3633;
        border-radius: 10px;
        padding: 7px 10px;
        selection-background-color: #B67C52;
        selection-color: #FFFFFF;
        gridline-color: #3C3633;
    }

    /* FOCUS */
    QLineEdit:focus,
    QTextEdit:focus,
    QPlainTextEdit:focus,
    QComboBox:focus,
    QSpinBox:focus,
    QTreeWidget:focus,
    QTableWidget:focus {
        border: 2px solid #B67C52;
    }

    /* BUTTONS */
    QPushButton {
        background-color: #B67C52;
        color: #1A1412;
        border: none;
        border-radius: 10px;
        padding: 8px 18px;
        font-weight: 600;
    }

    QPushButton:hover {
        background-color: #C98A60;
    }

    QPushButton:pressed {
        background-color: #9E6843;
    }

    QPushButton:disabled {
        background-color: #2A2422;
        color: #6F6660;
    }

    /* TOOL BUTTON */
    QToolButton {
        background-color: #232120;
        color: #EEEAE4;
        border: 1px solid #3C3633;
        border-radius: 8px;
        padding: 6px;
    }

    QToolButton:hover {
        background-color: #2C2927;
    }

    /* GROUP BOX */
    QGroupBox {
        border: 1px solid #3C3633;
        border-radius: 12px;
        margin-top: 14px;
        padding-top: 10px;
        color: #B67C52;
        font-weight: 600;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        left: 12px;
        padding: 0 6px;
    }

    /* TABS */
    QTabWidget::pane {
        border: 1px solid #3C3633;
        border-radius: 10px;
        background: #1E1C1B;
    }

    QTabBar::tab {
        background: #232120;
        color: #B9AEA6;
        border-radius: 8px;
        padding: 8px 18px;
        margin-right: 4px;
    }

    QTabBar::tab:selected {
        background: #B67C52;
        color: #1A1412;
    }

    QTabBar::tab:hover {
        background: #2C2927;
        color: #EEEAE4;
    }

    /* HEADERS */
    QHeaderView::section {
        background: #1E1C1B;
        color: #B67C52;
        border: none;
        border-bottom: 1px solid #3C3633;
        padding: 7px;
        font-weight: 600;
    }

    /* LISTS */
    QTreeWidget,
    QTableWidget {
        alternate-background-color: #1B1918;
    }

    QTreeWidget::item,
    QListWidget::item,
    QTableWidget::item {
        padding: 5px;
    }

    QTreeWidget::item:selected,
    QListWidget::item:selected,
    QTableWidget::item:selected {
        background-color: #B67C52;
        color: #1A1412;
    }

    /* MENU */
    QMenu {
        background-color: #232120;
        color: #EEEAE4;
        border: 1px solid #3C3633;
    }

    QMenu::item {
        padding: 6px 20px;
    }

    QMenu::item:selected {
        background-color: #B67C52;
        color: #1A1412;
    }

    /* MENUBAR */
    QMenuBar {
        background-color: #191817;
        color: #EEEAE4;
    }

    QMenuBar::item:selected {
        background-color: #2C2927;
    }

    /* TOOLTIP */
    QToolTip {
        background-color: #232120;
        color: #EEEAE4;
        border: 1px solid #B67C52;
        padding: 4px;
    }

    /* PROGRESS BAR */
    QProgressBar {
        background-color: #2A2422;
        border: none;
        border-radius: 6px;
        text-align: center;
        color: #EEEAE4;
    }

    QProgressBar::chunk {
        background-color: #B67C52;
        border-radius: 6px;
    }

    /* SCROLLBAR */
    QScrollBar:vertical {
        background: #191817;
        width: 10px;
    }

    QScrollBar::handle:vertical {
        background: #3C3633;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical:hover {
        background: #B67C52;
    }

    QScrollBar:horizontal {
        background: #191817;
        height: 10px;
    }

    QScrollBar::handle:horizontal {
        background: #3C3633;
        border-radius: 5px;
    }

    QScrollBar::handle:horizontal:hover {
        background: #B67C52;
    }

    /* SPLITTER */
    QSplitter::handle {
        background: #3C3633;
    }

    /* SLIDER */
    QSlider::groove:horizontal {
        background: #3C3633;
        height: 4px;
        border-radius: 2px;
    }

    QSlider::handle:horizontal {
        background: #B67C52;
        width: 14px;
        margin: -5px 0;
        border-radius: 7px;
    }

    /* INFO LABEL */
    QLabel#infoInline {
        color: #B9AEA6;
    }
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

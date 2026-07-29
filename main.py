import sys

from app.core.workers.scan_worker import ScanWorker
from app.db.database import Database
from app.ui.main_window import MainWindow
from app.ui.settings_store import SettingsStore
from app.ui.themes import apply_theme
from PySide6.QtWidgets import QApplication, QFileDialog


def main():
    db = Database()
    db.init_db()
    app = QApplication(sys.argv)

    settings = SettingsStore()
    apply_theme(app, settings.theme())

    window = MainWindow(db)

    folder = QFileDialog.getExistingDirectory(None, "Select Folder to Scan")

    if folder:
        window.scan_worker = ScanWorker(folder)
        window.scan_worker.done.connect(window._load_data)
        window.scan_worker.start()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

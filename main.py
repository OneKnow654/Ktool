import sys

from app.core.workers.scan_worker import ScanWorker
from app.db.database import Database
from app.ui.main_window import MainWindow
from app.ui.settings_store import SettingsStore
from app.ui.themes import apply_theme
from PySide6.QtWidgets import QApplication


def main():
    db = Database()
    db.init_db()
    app = QApplication(sys.argv)

    settings = SettingsStore()
    apply_theme(app, settings.theme())

    window = MainWindow(db)

    # Keep a reference to the worker
    window.scan_worker = ScanWorker(db, "./storage/raw_uploads")

    # Reload the UI when scanning finishes
    window.scan_worker.done.connect(window._load_data)

    window.scan_worker.start()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

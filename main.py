import sys

from app.core.workers.scan_worker import ScanWorker
from app.db.database import Database
from app.ui.main_window import MainWindow
from PySide6.QtWidgets import QApplication


def main():
    db = Database()
    db.init_db()

    app = QApplication(sys.argv)

    worker = ScanWorker(db, "./storage/raw_uploads")
    worker.start()

    window = MainWindow(db)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

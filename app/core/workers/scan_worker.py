from app.core.scanner import FolderScanner
from app.db.database import Database
from PySide6.QtCore import QThread, Signal


class ScanWorker(QThread):
    progress = Signal(int)
    done = Signal()

    def __init__(self, db, folder):
        super().__init__()
        self.db = db
        self.folder = folder

    def run(self):
        db = Database()
        scanner = FolderScanner(db)

        scanner.scan_folder(self.folder)

        self.progress.emit(100)
        self.done.emit()

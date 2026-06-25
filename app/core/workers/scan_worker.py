from app.core.scanner import FolderScanner
from PySide6.QtCore import QThread, Signal


class ScanWorker(QThread):
    progress = Signal(int)
    done = Signal()

    def __init__(self, db, folder):
        super().__init__()
        self.db = db
        self.folder = folder

    def run(self):
        scanner = FolderScanner(self.db)

        scanner.scan_folder(self.folder)

        self.progress.emit(100)
        self.done.emit()

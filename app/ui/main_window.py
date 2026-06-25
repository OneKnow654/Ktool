from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.services.assignment_service import AssignmentService
from app.services.audit_service import AuditService
from app.services.product_service import ProductService
from app.services.undo_service import UndoService
from app.utils.cache.image_cache import ImageCache


class MainWindow(QMainWindow):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.audit = AuditService(db)
        self.product_service = ProductService(db)
        self.assign_service = AssignmentService(db, self.audit)
        self.undo_service = UndoService(db)

        self.setWindowTitle("PAM System")
        self.resize(1200, 700)

        self._build_ui()
        self._load_data()

    # ---------------- UI ----------------
    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)
        splitter = QSplitter(Qt.Horizontal)

        # Search
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search assets...")
        self.search.textChanged.connect(self._filter_grid)
        layout.insertWidget(0, self.search)

        # LEFT: Product Tree
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Products"])

        # CENTER: Asset Grid
        self.cache = ImageCache()

        self.grid = QListWidget()
        self.grid.setIconSize(QSize(120, 120))
        self.grid.setViewMode(QListWidget.IconMode)
        self.grid.setResizeMode(QListWidget.Adjust)
        self.grid.setMovement(QListWidget.Static)
        self.grid.setSpacing(10)

        self.grid.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.grid.setDragEnabled(True)
        self.grid.setAcceptDrops(True)
        self.grid.setDragDropMode(QAbstractItemView.DragDrop)

        self.grid.setUniformItemSizes(True)
        self.grid.setWordWrap(True)

        # RIGHT: Inspector (DEFINE BEFORE USING)
        self.inspector = QWidget()
        inspector_layout = QVBoxLayout(self.inspector)

        self.preview = QLabel("Select an image")
        self.preview.setAlignment(Qt.AlignCenter)
        inspector_layout.addWidget(self.preview)

        # ADD WIDGETS ONCE ONLY
        splitter.addWidget(self.tree)
        splitter.addWidget(self.grid)
        splitter.addWidget(self.inspector)

        self.grid.itemClicked.connect(self._on_select)

        splitter.setSizes([200, 700, 300])
        layout.addWidget(splitter)

    # ---------------- DATA LOAD ----------------
    def _load_data(self):
        self.grid.clear()

        self.files = self.db.fetch_all_files()

        # load only metadata first (NO thumbnails yet)
        for file in self.files:
            file_id, filename, *_ = file

            item = QListWidgetItem(filename)
            item.setData(1, file_id)

            self.grid.addItem(item)

        # start lazy thumbnail loading
        self._load_thumbnails_async()

    # ---------------- PREVIEW ----------------
    def _on_select(self, item):
        file_id = item.data(1)

        file = self.db.fetch_file_by_id(file_id)
        if not file:
            return

        path = file[3]

        pixmap = QPixmap(path)

        if pixmap.isNull():
            self.preview.setText("No preview available")
        else:
            self.preview.setPixmap(pixmap.scaled(300, 300, Qt.KeepAspectRatio))

    def get_selected_file_ids(self):
        items = self.grid.selectedItems()
        return [item.data(1) for item in items]

    def bulk_assign(self, product, variant):
        file_ids = self.get_selected_file_ids()

        for fid in file_ids:
            self.assign_service.assign(fid, product, variant)

    def _filter_grid(self, text):
        for i in range(self.grid.count()):
            item = self.grid.item(i)
            item.setHidden(text.lower() not in item.text().lower())

    def _load_thumbnails_async(self):
        from app.core.workers.thumbnail_worker import ThumbnailWorker

        for i in range(self.grid.count()):
            item = self.grid.item(i)
            file_id = item.data(1)

            file = self.db.fetch_file_by_id(file_id)
            if not file:
                continue

            path = file[3]

            worker = ThumbnailWorker(file_id, path)
            worker.loaded.connect(self._set_thumbnail)
            worker.start()

        def _set_thumbnail(self, file_id, thumb_path):
            if not thumb_path:
                return

            for i in range(self.grid.count()):
                item = self.grid.item(i)

                if item.data(1) == file_id:
                    item.setIcon(QIcon(thumb_path))
                    break

import os

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLineEdit,
    QMainWindow,
    QSplitter,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.services.assignment_service import AssignmentService
from app.services.audit_service import AuditService
from app.services.product_service import ProductService
from app.services.undo_service import UndoService
from app.ui.image_preview import ImagePreviewPanel
from app.ui.properties_panel import PropertiesPanel
from app.ui.thumbnail_strip import ThumbnailStrip


class MainWindow(QMainWindow):
    STORAGE_ROOT = "./storage"

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.audit = AuditService(db)
        self.product_service = ProductService(db)
        self.assign_service = AssignmentService(db, self.audit)
        self.undo_service = UndoService(db)

        self.thumbnail_workers = []
        self.files = []
        self._current_file_id = None
        self._active_folder = None

        self.setWindowTitle("PAM System")
        self.resize(1400, 800)

        self._build_ui()
        self._load_data()

    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        outer = QVBoxLayout(root)
        outer.setContentsMargins(6, 6, 6, 6)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search images...")
        self.search.textChanged.connect(self._filter_images)
        outer.addWidget(self.search)

        main_splitter = QSplitter(Qt.Horizontal)

        # LEFT — folders
        self.folder_tree = QTreeWidget()
        self.folder_tree.setHeaderLabel("Folders")
        self.folder_tree.setMinimumWidth(180)
        self.folder_tree.itemClicked.connect(self._on_folder_selected)

        # CENTER — preview (top) + thumbnail strip (bottom)
        center = QSplitter(Qt.Vertical)
        self.preview = ImagePreviewPanel()
        self.thumbnail_strip = ThumbnailStrip()
        center.addWidget(self.preview)
        center.addWidget(self.thumbnail_strip)
        center.setSizes([560, 160])
        center.setStretchFactor(0, 1)
        center.setStretchFactor(1, 0)

        # RIGHT — properties / tags / assign
        self.properties = PropertiesPanel()
        self.properties.setMinimumWidth(260)

        main_splitter.addWidget(self.folder_tree)
        main_splitter.addWidget(center)
        main_splitter.addWidget(self.properties)
        main_splitter.setSizes([220, 860, 280])

        outer.addWidget(main_splitter)

        self.thumbnail_strip.item_selected.connect(self._on_select)
        self.properties.tag_added.connect(self._on_tag_added)
        self.properties.assign_requested.connect(self._on_assign)

    def _load_data(self):
        self.files = self.db.fetch_all_files()
        self._populate_folder_tree()
        self._refresh_thumbnail_strip()
        self._load_tag_suggestions()

        if self.thumbnail_strip.get_file_ids():
            self._on_select(self.thumbnail_strip.get_file_ids()[0])
        else:
            self.preview.clear_preview()
            self.properties.clear()

    def _populate_folder_tree(self):
        self.folder_tree.clear()

        all_item = QTreeWidgetItem(["All Files"])
        all_item.setData(0, Qt.UserRole, None)
        self.folder_tree.addTopLevelItem(all_item)

        folder_nodes: dict[str, QTreeWidgetItem] = {}

        for file in self.files:
            folder = os.path.normpath(os.path.dirname(file[3]))
            if folder not in folder_nodes:
                parts = folder.split(os.sep)
                parent = all_item
                built = ""

                for part in parts:
                    if not part:
                        continue
                    built = os.path.join(built, part) if built else part
                    if built not in folder_nodes:
                        node = QTreeWidgetItem([part])
                        node.setData(0, Qt.UserRole, built)
                        parent.addChild(node)
                        folder_nodes[built] = node
                    parent = folder_nodes[built]

        self.folder_tree.expandToDepth(1)
        self.folder_tree.setCurrentItem(all_item)
        self._active_folder = None

    def _files_for_active_folder(self):
        if self._active_folder is None:
            return self.files

        return [
            f
            for f in self.files
            if os.path.normpath(os.path.dirname(f[3])) == self._active_folder
        ]

    def _refresh_thumbnail_strip(self):
        self.thumbnail_workers = []
        self.thumbnail_strip.clear()

        visible_files = self._files_for_active_folder()
        for file in visible_files:
            file_id, filename, *_ = file
            self.thumbnail_strip.add_item(file_id, filename)

        self._load_thumbnails_async()
        self.search.textChanged.emit(self.search.text())

    def _on_folder_selected(self, item, _column):
        self._active_folder = item.data(0, Qt.UserRole)
        self._refresh_thumbnail_strip()

        ids = self.thumbnail_strip.get_file_ids()
        if ids:
            self._on_select(ids[0])
        else:
            self._current_file_id = None
            self.preview.clear_preview()
            self.properties.clear()

    def _on_select(self, file_id):
        self._current_file_id = file_id
        file = self.db.fetch_file_by_id(file_id)
        if not file:
            return

        self.thumbnail_strip.select_file(file_id)
        self.preview.show_image(file_id, file[3])

        tags = self.db.get_file_tags(file_id)
        self.properties.set_file(file, tags)

    def _on_tag_added(self, tag_name):
        if not self._current_file_id:
            return

        self.db.add_file_tag(self._current_file_id, tag_name)
        tags = self.db.get_file_tags(self._current_file_id)
        file = self.db.fetch_file_by_id(self._current_file_id)
        self.properties.set_file(file, tags)
        self._load_tag_suggestions()

    def _on_assign(self, product, variant):
        if not self._current_file_id:
            return

        self.assign_service.assign(self._current_file_id, product, variant)
        self.files = self.db.fetch_all_files()
        self._populate_folder_tree()
        self._refresh_thumbnail_strip()
        self._on_select(self._current_file_id)

    def _load_tag_suggestions(self):
        self.properties.set_tag_suggestions(self.db.get_all_tags())

    def get_selected_file_ids(self):
        selected = self.thumbnail_strip.get_selected_file_ids()
        if selected:
            return selected
        if self._current_file_id:
            return [self._current_file_id]
        return []

    def bulk_assign(self, product, variant):
        for fid in self.get_selected_file_ids():
            self.assign_service.assign(fid, product, variant)
        self._load_data()

    def _filter_images(self, text):
        self.thumbnail_strip.apply_filter(text)

    def _load_thumbnails_async(self):
        from app.core.workers.thumbnail_worker import ThumbnailWorker

        for file_id in self.thumbnail_strip.get_file_ids():
            file = self.db.fetch_file_by_id(file_id)
            if not file:
                continue

            worker = ThumbnailWorker(file_id, file[3])
            worker.loaded.connect(self._set_thumbnail)
            self.thumbnail_workers.append(worker)
            worker.start()

    def _set_thumbnail(self, file_id, thumb_path):
        self.thumbnail_strip.set_thumbnail(file_id, thumb_path)

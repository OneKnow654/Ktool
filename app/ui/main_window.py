import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QImageReader
from PySide6.QtWidgets import (
    QApplication,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QSplitter,
    QTabWidget,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.services.assignment_service import AssignmentService
from app.services.audit_service import AuditService
from app.services.file_service import FileService
from app.services.product_service import ProductService
from app.services.undo_service import UndoService
from app.ui.image_preview import ImagePreviewPanel
from app.ui.product_tree import ProductTree
from app.ui.properties_panel import PropertiesPanel
from app.ui.settings_store import SettingsStore
from app.ui.themes import apply_theme
from app.ui.thumbnail_strip import ThumbnailStrip
from app.utils.cache.image_cache import ImageCache


class MainWindow(QMainWindow):
    STORAGE_ROOT = "./storage"

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.audit = AuditService(db)
        self.product_service = ProductService(db)
        self.assign_service = AssignmentService(db, self.audit)
        self.file_service = FileService(db, self.audit)
        self.undo_service = UndoService(db, self.audit)
        self.settings = SettingsStore()
        self.image_cache = ImageCache()

        self.files = []
        self._files_meta: dict = {}
        self._current_file_id = None
        self._active_folder = None

        self.setWindowTitle("PAM System")
        self.resize(1400, 800)

        self._build_ui()
        self._apply_theme(self.settings.theme())
        self._load_data()

    def _apply_theme(self, theme_name: str):
        app = QApplication.instance()
        if app:
            applied = apply_theme(app, theme_name)
            self.settings.set_theme(applied)
            self.properties.set_theme(applied)

    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        outer = QVBoxLayout(root)
        outer.setContentsMargins(6, 6, 6, 6)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search by name, tag, or product...")
        self.search.textChanged.connect(self._filter_images)
        outer.addWidget(self.search)

        main_splitter = QSplitter(Qt.Horizontal)

        left_tabs = QTabWidget()
        left_tabs.setMinimumWidth(200)

        self.folders = QTreeWidget()
        self.folders.setHeaderLabel("Folders")
        self.folders.itemClicked.connect(self._on_folder_selected)

        self.product_tree = ProductTree()
        self.product_tree.files_dropped.connect(self._on_drag_assign)

        left_tabs.addTab(self.folders, "Folders")
        left_tabs.addTab(self.product_tree, "Products")

        center = QSplitter(Qt.Vertical)
        self.preview = ImagePreviewPanel()
        self.thumbnail_strip = ThumbnailStrip()
        center.addWidget(self.preview)
        center.addWidget(self.thumbnail_strip)
        center.setSizes([560, 160])
        center.setStretchFactor(0, 1)
        center.setStretchFactor(1, 0)

        self.properties = PropertiesPanel()
        self.properties.setMinimumWidth(300)
        self.properties.set_show_variant(self.settings.show_variant())

        main_splitter.addWidget(left_tabs)
        main_splitter.addWidget(center)
        main_splitter.addWidget(self.properties)
        main_splitter.setSizes([220, 860, 300])

        outer.addWidget(main_splitter)

        self.thumbnail_strip.item_selected.connect(self._on_select)
        self.thumbnail_strip.selection_changed.connect(self._on_selection_changed)
        self.properties.tag_added.connect(self._on_tag_added)
        self.properties.tag_removed.connect(self._on_tag_removed)
        self.properties.assign_requested.connect(self._on_assign)
        self.properties.unassign_requested.connect(self._on_unassign)
        self.properties.rename_requested.connect(self._on_rename)
        self.properties.bulk_rename_requested.connect(self._on_bulk_rename)
        self.properties.undo_requested.connect(self._on_undo)
        self.properties.product_created.connect(self._on_product_created)
        self.properties.product_deleted.connect(self._on_product_deleted)
        self.properties.settings_changed.connect(self._on_settings_changed)
        self.properties.theme_changed.connect(self._on_theme_changed)

    def _load_data(self):
        self.files = self.db.fetch_all_files()
        self._files_meta = self.db.get_files_metadata()
        self._populate_folder_tree()
        self._refresh_products()
        self._refresh_thumbnail_strip()
        self._load_tag_suggestions()

        ids = self.thumbnail_strip.get_file_ids()
        if ids:
            self._on_select(ids[0])
        else:
            self._current_file_id = None
            self.preview.clear_preview()
            self.properties.clear()

    def _populate_folder_tree(self):
        self.folders.clear()

        all_item = QTreeWidgetItem(["All Files"])
        all_item.setData(0, Qt.UserRole, None)
        self.folders.addTopLevelItem(all_item)

        folder_nodes: dict[str, QTreeWidgetItem] = {}

        for file in self.files:
            folder = os.path.normpath(os.path.dirname(file[3]))
            if folder in folder_nodes:
                continue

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

        self.folders.expandToDepth(1)
        self.folders.setCurrentItem(all_item)
        self._active_folder = None

    def _refresh_products(self):
        products = self.product_service.get_products()
        variants_by_product: dict[int, list] = {}
        variants_by_name: dict[str, list[str]] = {}

        for product in products:
            pid, name = product[0], product[1]
            variants = self.product_service.get_variants(pid)
            variants_by_product[pid] = variants
            variants_by_name[name] = [v[2] for v in variants]

        show_variants = self.settings.show_variant()
        self.product_tree.populate(products, variants_by_product, show_variants)
        self.properties.set_products(products)
        self.properties.set_variants_map(variants_by_name)

    def _files_for_active_folder(self):
        if self._active_folder is None:
            return self.files
        return [
            f
            for f in self.files
            if os.path.normpath(os.path.dirname(f[3])) == self._active_folder
        ]

    def _refresh_thumbnail_strip(self):
        self.thumbnail_strip.clear()

        for file in self._files_for_active_folder():
            file_id, filename, *_ = file
            self.thumbnail_strip.add_item(file_id, filename)
            self._load_thumbnail(file_id, file[3])

        self._filter_images(self.search.text())

    def _load_thumbnail(self, file_id: int, path: str):
        thumb = self.image_cache.get_thumbnail(path)
        self.thumbnail_strip.set_thumbnail(file_id, thumb or "", path)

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
        self._update_properties_panel()

    def _on_selection_changed(self, _file_ids):
        if self.thumbnail_strip.get_selected_file_ids():
            primary = self.thumbnail_strip.get_selected_file_ids()[-1]
            self._current_file_id = primary
        self._update_properties_panel()

    def _update_properties_panel(self):
        if not self._current_file_id:
            self.properties.clear()
            return

        file = self.db.fetch_file_by_id(self._current_file_id)
        if not file:
            return

        self.thumbnail_strip.select_file(self._current_file_id)
        self.preview.show_image(self._current_file_id, file[3])

        width, height = self._image_dimensions(file[3])
        tags = self.db.get_file_tags(self._current_file_id)
        count = len(self.get_selected_file_ids())
        self.properties.set_file(file, tags, width, height, count)

    def _image_dimensions(self, path: str):
        reader = QImageReader(path)
        size = reader.size()
        if size.isValid():
            return size.width(), size.height()
        return None, None

    def _on_tag_added(self, tag_name):
        file_ids = self.get_selected_file_ids()
        if not file_ids:
            return

        for fid in file_ids:
            self.db.add_file_tag(fid, tag_name)
            self.audit.log("tag_add", fid, tag_name, "")

        self._files_meta = self.db.get_files_metadata()
        self._load_tag_suggestions()
        self._update_properties_panel()

    def _on_tag_removed(self, tag_name):
        file_ids = self.get_selected_file_ids()
        if not file_ids:
            return

        for fid in file_ids:
            self.db.remove_file_tag(fid, tag_name)
            self.audit.log("tag_remove", fid, tag_name, "")

        self._files_meta = self.db.get_files_metadata()
        self._update_properties_panel()

    def _on_assign(self, product, variant):
        file_ids = self.get_selected_file_ids()
        if not file_ids:
            return

        for fid in file_ids:
            self.assign_service.assign(fid, product, variant)

        self._load_data()

    def _on_unassign(self):
        file_ids = self.get_selected_file_ids()
        if not file_ids:
            return

        for fid in file_ids:
            self.assign_service.unassign(fid)

        self._load_data()

    def _on_rename(self, new_name):
        file_ids = self.get_selected_file_ids()
        if len(file_ids) != 1:
            return

        self.file_service.rename_file(file_ids[0], new_name)
        self._reload_after_file_change()

    def _on_bulk_rename(self, prefix, suffix, numbered, start):
        file_ids = self.get_selected_file_ids()
        if len(file_ids) < 2:
            return

        self.file_service.bulk_rename(
            file_ids, prefix=prefix, suffix=suffix, numbered=numbered, start=start
        )
        self._reload_after_file_change()

    def _on_undo(self):
        file_ids = self.get_selected_file_ids()
        if not file_ids:
            return

        if self.undo_service.undo_last_action(file_ids[0]):
            self._reload_after_file_change()
        else:
            QMessageBox.information(self, "Undo", "Nothing to undo for this image.")

    def _on_drag_assign(self, file_ids, product, variant):
        for fid in file_ids:
            self.assign_service.assign(fid, product, variant)
        self._load_data()

    def _on_product_created(self, name, sku):
        if self.product_service.get_product_by_name(name):
            return
        self.product_service.create_product(name, sku or "")
        self.audit.log("product_create", 0, name, sku or "")
        self._refresh_products()

    def _on_product_deleted(self, product_id):
        product = next(
            (p for p in self.product_service.get_products() if p[0] == product_id),
            None,
        )
        if not product:
            return

        reply = QMessageBox.question(
            self,
            "Delete Product",
            f"Delete product \"{product[1]}\"?\n"
            f"All assigned images will be moved to raw_uploads.",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        moved = self.product_service.delete_product(
            product_id, assign_service=self.assign_service
        )
        self.audit.log("product_delete", 0, product[1], str(moved))
        self._load_data()
        if moved:
            QMessageBox.information(
                self,
                "Product Deleted",
                f"Moved {moved} image(s) to raw_uploads.",
            )

    def _on_settings_changed(self):
        show = self.properties.show_variant_cb.isChecked()
        self.settings.set_show_variant(show)
        self._refresh_products()

    def _on_theme_changed(self, theme_name: str):
        self._apply_theme(theme_name)

    def _reload_after_file_change(self):
        self.files = self.db.fetch_all_files()
        self._files_meta = self.db.get_files_metadata()
        self._populate_folder_tree()
        self._refresh_thumbnail_strip()
        if self._current_file_id:
            self._update_properties_panel()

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
        self._on_assign(product, variant)

    def _filter_images(self, text):
        needle = text.lower().strip()
        folder_files = self._files_for_active_folder()
        folder_ids = {f[0] for f in folder_files}

        if not needle:
            visible = folder_ids
        else:
            visible = set()
            for file_id in folder_ids:
                meta = self._files_meta.get(file_id, {})
                if needle in meta.get("filename", ""):
                    visible.add(file_id)
                elif needle in meta.get("product", ""):
                    visible.add(file_id)
                elif any(needle in tag for tag in meta.get("tags", [])):
                    visible.add(file_id)

        self.thumbnail_strip.set_filter(visible)

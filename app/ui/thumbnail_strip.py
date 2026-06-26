from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QDrag, QIcon, QPixmap
from PySide6.QtWidgets import (
    QAbstractItemView,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.ui.product_tree import MIME_FILE_IDS


class ThumbnailList(QListWidget):
    def startDrag(self, supportedActions):
        items = self.selectedItems()
        if not items:
            return

        file_ids = [str(item.data(Qt.UserRole)) for item in items]
        drag = QDrag(self)
        mime = self.mimeData(items)
        mime.setData(MIME_FILE_IDS, ",".join(file_ids).encode())
        drag.setMimeData(mime)

        icon = items[0].icon()
        if not icon.isNull():
            drag.setPixmap(icon.pixmap(self.iconSize()))

        drag.exec(Qt.CopyAction)


class ThumbnailStrip(QWidget):
    item_selected = Signal(int)
    selection_changed = Signal(list)

    THUMB_SIZE = 88
    TEXT_HEIGHT = 20

    def __init__(self, parent=None):
        super().__init__(parent)
        self._items: dict[int, QListWidgetItem] = {}
        self._grid_h = self.THUMB_SIZE + self.TEXT_HEIGHT + 12

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.header = QLabel("Images")
        self.header.setObjectName("infoInline")
        layout.addWidget(self.header)

        self.list = ThumbnailList()
        self.list.setViewMode(QListWidget.IconMode)
        self.list.setFlow(QListWidget.LeftToRight)
        self.list.setWrapping(False)
        self.list.setIconSize(QSize(self.THUMB_SIZE, self.THUMB_SIZE))
        self.list.setGridSize(QSize(self.THUMB_SIZE + 24, self._grid_h))
        self.list.setMinimumHeight(self._grid_h + 24)
        self.list.setMaximumHeight(self._grid_h + 24)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.list.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.list.setSpacing(4)
        self.list.setUniformItemSizes(True)
        self.list.setDragEnabled(True)
        self.list.setDragDropMode(QAbstractItemView.DragOnly)
        self.list.itemClicked.connect(self._on_item_clicked)
        self.list.itemSelectionChanged.connect(self._on_selection_changed)

        layout.addWidget(self.list)

    def clear(self):
        self.list.clear()
        self._items.clear()

    def add_item(self, file_id: int, filename: str):
        item = QListWidgetItem()
        item.setData(Qt.UserRole, file_id)
        item.setToolTip(filename)
        item.setText(filename)
        item.setTextAlignment(Qt.AlignHCenter)
        item.setSizeHint(QSize(self.THUMB_SIZE + 24, self._grid_h))
        self.list.addItem(item)
        self._items[file_id] = item

    def set_thumbnail(self, file_id: int, thumb_path: str, source_path: str = ""):
        item = self._items.get(file_id)
        if not item:
            return

        pixmap = QPixmap()
        if thumb_path:
            pixmap = QPixmap(thumb_path)
        if pixmap.isNull() and source_path:
            pixmap = QPixmap(source_path)

        if pixmap.isNull():
            return

        scaled = pixmap.scaled(
            self.THUMB_SIZE,
            self.THUMB_SIZE,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )
        item.setIcon(QIcon(scaled))

    def update_filename(self, file_id: int, filename: str):
        item = self._items.get(file_id)
        if item:
            item.setText(filename)
            item.setToolTip(filename)

    def select_file(self, file_id: int):
        item = self._items.get(file_id)
        if item:
            self.list.setCurrentItem(item)

    def get_file_ids(self):
        return list(self._items.keys())

    def get_selected_file_ids(self):
        return [item.data(Qt.UserRole) for item in self.list.selectedItems()]

    def set_filter(self, visible_ids: set[int]):
        for file_id, item in self._items.items():
            item.setHidden(file_id not in visible_ids)

    def set_selection_label(self, count: int):
        if count <= 1:
            self.header.setText("Images")
        else:
            self.header.setText(f"Images ({count} selected)")

    def _on_item_clicked(self, item):
        file_id = item.data(Qt.UserRole)
        if file_id is not None:
            self.item_selected.emit(file_id)

    def _on_selection_changed(self):
        ids = self.get_selected_file_ids()
        self.set_selection_label(len(ids))
        self.selection_changed.emit(ids)

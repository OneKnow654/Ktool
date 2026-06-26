from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QAbstractItemView,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)


class ThumbnailStrip(QWidget):
    item_selected = Signal(int)

    THUMB_SIZE = 96

    def __init__(self, parent=None):
        super().__init__(parent)
        self._items: dict[int, QListWidgetItem] = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        header = QLabel("Images")
        header.setStyleSheet("font-weight: bold; padding: 4px;")
        layout.addWidget(header)

        self.list = QListWidget()
        self.list.setViewMode(QListWidget.IconMode)
        self.list.setFlow(QListWidget.LeftToRight)
        self.list.setWrapping(False)
        self.list.setIconSize(QSize(self.THUMB_SIZE, self.THUMB_SIZE))
        self.list.setGridSize(QSize(self.THUMB_SIZE + 16, self.THUMB_SIZE + 32))
        self.list.setFixedHeight(self.THUMB_SIZE + 48)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.list.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.list.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.list.setSpacing(8)
        self.list.itemClicked.connect(self._on_item_clicked)

        layout.addWidget(self.list)

    def clear(self):
        self.list.clear()
        self._items.clear()

    def add_item(self, file_id: int, filename: str):
        item = QListWidgetItem(filename)
        item.setData(Qt.UserRole, file_id)
        item.setToolTip(filename)
        item.setTextAlignment(Qt.AlignHCenter)
        self.list.addItem(item)
        self._items[file_id] = item

    def set_thumbnail(self, file_id: int, thumb_path: str):
        item = self._items.get(file_id)
        if item and thumb_path:
            item.setIcon(QIcon(thumb_path))

    def select_file(self, file_id: int):
        item = self._items.get(file_id)
        if item:
            self.list.setCurrentItem(item)

    def get_file_ids(self):
        return list(self._items.keys())

    def get_selected_file_ids(self):
        return [item.data(Qt.UserRole) for item in self.list.selectedItems()]

    def apply_filter(self, text: str):
        needle = text.lower()
        for file_id, item in self._items.items():
            item.setHidden(needle not in item.text().lower())

    def _on_item_clicked(self, item):
        file_id = item.data(Qt.UserRole)
        if file_id is not None:
            self.item_selected.emit(file_id)

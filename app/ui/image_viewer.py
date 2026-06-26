from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QPainter, QPen, QPixmap
from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsScene, QGraphicsView


class AssetPixmapItem(QGraphicsPixmapItem):
    PLACEHOLDER_SIZE = 200

    def __init__(self, filename: str):
        super().__init__()
        self._filename = filename
        self.setFlags(
            QGraphicsPixmapItem.ItemIsSelectable | QGraphicsPixmapItem.ItemIsFocusable
        )

    def boundingRect(self):
        if self.pixmap().isNull():
            return QRectF(0, 0, self.PLACEHOLDER_SIZE, self.PLACEHOLDER_SIZE)
        return super().boundingRect()

    def paint(self, painter, option, widget=None):
        if self.pixmap().isNull():
            rect = self.boundingRect()
            painter.setPen(QPen(Qt.gray))
            painter.drawRect(rect)
            painter.drawText(rect, Qt.AlignCenter, self._filename)
        else:
            super().paint(painter, option, widget)


class ImageViewer(QGraphicsView):
    asset_selected = Signal(int)

    SPACING = 20
    MIN_COL_WIDTH = 180
    ZOOM_FACTOR = 1.15

    def __init__(self, parent=None):
        super().__init__(parent)
        self._items: dict[int, AssetPixmapItem] = {}
        self._filter_text = ""

        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)

        self.setRenderHints(
            QPainter.RenderHint.SmoothPixmapTransform
            | QPainter.RenderHint.Antialiasing
        )
        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setRubberBandSelectionMode(Qt.IntersectsItemShape)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorViewCenter)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setBackgroundBrush(Qt.darkGray)

        self.scene.selectionChanged.connect(self._on_selection_changed)

    def clear(self):
        self.scene.clear()
        self._items.clear()
        self.resetTransform()

    def add_asset(self, file_id: int, filename: str):
        item = AssetPixmapItem(filename)
        item.setData(1, file_id)
        item.setData(2, filename)
        self.scene.addItem(item)
        self._items[file_id] = item

    def set_thumbnail(self, file_id: int, thumb_path: str):
        item = self._items.get(file_id)
        if not item or not thumb_path:
            return

        pixmap = QPixmap(thumb_path)
        if pixmap.isNull():
            return

        item.setPixmap(pixmap)
        self.relayout()

    def get_file_ids(self):
        return list(self._items.keys())

    def get_selected_file_ids(self):
        return [item.data(1) for item in self.scene.selectedItems() if item.data(1)]

    def apply_filter(self, text: str):
        self._filter_text = text.lower()
        for file_id, item in self._items.items():
            filename = item.data(2) or ""
            item.setVisible(self._filter_text in filename.lower())
        self.relayout()

    def relayout(self):
        visible = [item for item in self._items.values() if item.isVisible()]
        if not visible:
            self.scene.setSceneRect(0, 0, 0, 0)
            return

        cols = max(1, int(self.viewport().width() / self.MIN_COL_WIDTH))
        x, y = 0.0, 0.0
        row_height = 0.0
        col = 0

        for item in visible:
            rect = item.boundingRect()
            if col >= cols:
                col = 0
                x = 0.0
                y += row_height + self.SPACING
                row_height = 0.0

            item.setPos(x, y)
            row_height = max(row_height, rect.height())
            x += rect.width() + self.SPACING
            col += 1

        self._update_scene_rect()

    def reset_zoom(self):
        self.resetTransform()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.relayout()

    def wheelEvent(self, event):
        if event.modifiers() & Qt.ControlModifier:
            factor = (
                self.ZOOM_FACTOR
                if event.angleDelta().y() > 0
                else 1 / self.ZOOM_FACTOR
            )
            self.scale(factor, factor)
            event.accept()
            return
        super().wheelEvent(event)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_0 and event.modifiers() & Qt.ControlModifier:
            self.reset_zoom()
            event.accept()
            return
        super().keyPressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton and self.itemAt(event.position().toPoint()) is None:
            self.reset_zoom()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

    def _on_selection_changed(self):
        selected = self.scene.selectedItems()
        if selected:
            file_id = selected[-1].data(1)
            if file_id is not None:
                self.asset_selected.emit(file_id)

    def _update_scene_rect(self):
        rect = QRectF()
        for item in self._items.values():
            if item.isVisible():
                rect = rect.united(item.sceneBoundingRect())

        margin = 40
        rect.adjust(-margin, -margin, margin, margin)
        self.scene.setSceneRect(rect)

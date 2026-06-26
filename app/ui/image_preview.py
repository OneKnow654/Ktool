from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsScene, QGraphicsView


class ImagePreviewPanel(QGraphicsView):
    ZOOM_FACTOR = 1.15

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pixmap_item = QGraphicsPixmapItem()
        self._file_id = None

        self.scene = QGraphicsScene(self)
        self.scene.addItem(self._pixmap_item)
        self.setScene(self.scene)

        self.setRenderHints(
            QPainter.RenderHint.SmoothPixmapTransform
            | QPainter.RenderHint.Antialiasing
        )
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorViewCenter)
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setBackgroundBrush(Qt.black)

    def show_image(self, file_id: int, path: str):
        self._file_id = file_id
        pixmap = QPixmap(path)

        if pixmap.isNull():
            self._pixmap_item.setPixmap(QPixmap())
            self.scene.setSceneRect(0, 0, 0, 0)
            return

        self._pixmap_item.setPixmap(pixmap)
        self._pixmap_item.setPos(0, 0)
        self.scene.setSceneRect(self._pixmap_item.boundingRect())
        self.resetTransform()
        self.fitInView(self._pixmap_item, Qt.KeepAspectRatio)

    def clear_preview(self):
        self._file_id = None
        self._pixmap_item.setPixmap(QPixmap())
        self.scene.setSceneRect(0, 0, 0, 0)
        self.resetTransform()

    def reset_zoom(self):
        self.resetTransform()
        if not self._pixmap_item.pixmap().isNull():
            self.fitInView(self._pixmap_item, Qt.KeepAspectRatio)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if not self._pixmap_item.pixmap().isNull() and self.transform().m11() == 1.0:
            self.fitInView(self._pixmap_item, Qt.KeepAspectRatio)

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

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.reset_zoom()
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

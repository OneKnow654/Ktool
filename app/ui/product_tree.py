from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QDrag, QDropEvent
from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem


MIME_FILE_IDS = "application/x-pam-file-ids"


class ProductTree(QTreeWidget):
    files_dropped = Signal(list, str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderLabel("Products")
        self.setAcceptDrops(True)
        self.setDragDropMode(QTreeWidget.DropOnly)
        self.setSelectionMode(QTreeWidget.SingleSelection)

    def dragEnterEvent(self, event):
        if event.mimeData().hasFormat(MIME_FILE_IDS):
            event.acceptProposedAction()
        else:
            super().dragEnterEvent(event)

    def dragMoveEvent(self, event):
        if event.mimeData().hasFormat(MIME_FILE_IDS):
            event.acceptProposedAction()
        else:
            super().dragMoveEvent(event)

    def dropEvent(self, event: QDropEvent):
        mime = event.mimeData()
        if not mime.hasFormat(MIME_FILE_IDS):
            super().dropEvent(event)
            return

        item = self.itemAt(event.position().toPoint())
        if not item:
            event.ignore()
            return

        product = item.data(0, Qt.UserRole + 1)
        variant = item.data(0, Qt.UserRole + 2) or ""
        if not product:
            event.ignore()
            return

        raw = bytes(mime.data(MIME_FILE_IDS)).decode()
        file_ids = [int(x) for x in raw.split(",") if x]
        if file_ids:
            self.files_dropped.emit(file_ids, product, variant)
            event.acceptProposedAction()

    def populate(self, products: list, variants_by_product: dict, show_variants: bool):
        self.clear()

        for product in products:
            pid, name, sku = product[0], product[1], product[2]
            label = name if not sku else f"{name} ({sku})"
            product_item = QTreeWidgetItem([label])
            product_item.setData(0, Qt.UserRole + 1, name)
            product_item.setData(0, Qt.UserRole + 2, "")
            self.addTopLevelItem(product_item)

            if show_variants:
                for variant in variants_by_product.get(pid, []):
                    vid, vname = variant[0], variant[2]
                    variant_item = QTreeWidgetItem([vname])
                    variant_item.setData(0, Qt.UserRole + 1, name)
                    variant_item.setData(0, Qt.UserRole + 2, vname)
                    product_item.addChild(variant_item)

            product_item.setExpanded(True)

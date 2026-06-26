from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class PropertiesPanel(QWidget):
    tag_added = Signal(str)
    assign_requested = Signal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._file_id = None
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)

        title = QLabel("Properties")
        title.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(title)

        info_group = QGroupBox("File Info")
        info_form = QFormLayout(info_group)
        self.filename_label = QLabel("—")
        self.filename_label.setWordWrap(True)
        self.status_label = QLabel("—")
        self.path_label = QLabel("—")
        self.path_label.setWordWrap(True)
        info_form.addRow("Name:", self.filename_label)
        info_form.addRow("Status:", self.status_label)
        info_form.addRow("Path:", self.path_label)
        layout.addWidget(info_group)

        tags_group = QGroupBox("Tags")
        tags_layout = QVBoxLayout(tags_group)

        tag_row = QHBoxLayout()
        self.tag_input = QLineEdit()
        self.tag_input.setPlaceholderText("New tag...")
        self.tag_add_btn = QPushButton("Add")
        tag_row.addWidget(self.tag_input)
        tag_row.addWidget(self.tag_add_btn)
        tags_layout.addLayout(tag_row)

        self.tag_list = QListWidget()
        self.tag_list.setMaximumHeight(120)
        tags_layout.addWidget(self.tag_list)

        self.tag_suggestions = QComboBox()
        self.tag_suggestions.addItem("Pick existing tag...")
        tags_layout.addWidget(self.tag_suggestions)

        layout.addWidget(tags_group)

        assign_group = QGroupBox("Assign")
        assign_form = QFormLayout(assign_group)
        self.product_input = QLineEdit()
        self.product_input.setPlaceholderText("Product name")
        self.variant_input = QLineEdit()
        self.variant_input.setPlaceholderText("Variant name")
        assign_form.addRow("Product:", self.product_input)
        assign_form.addRow("Variant:", self.variant_input)

        self.assign_btn = QPushButton("Assign to Product")
        self.assign_btn.setEnabled(False)
        assign_form.addRow(self.assign_btn)

        layout.addWidget(assign_group)
        layout.addStretch()

        self.tag_add_btn.clicked.connect(self._on_add_tag)
        self.tag_input.returnPressed.connect(self._on_add_tag)
        self.tag_suggestions.currentTextChanged.connect(self._on_suggestion_picked)
        self.assign_btn.clicked.connect(self._on_assign)

    def set_file(self, file_record, tags: list[str]):
        if not file_record:
            self.clear()
            return

        self._file_id = file_record[0]
        self.filename_label.setText(file_record[1] or "—")
        self.status_label.setText(file_record[5] or "unassigned")
        self.path_label.setText(file_record[3] or "—")

        self.tag_list.clear()
        for tag in tags:
            self.tag_list.addItem(tag)

        self.tag_input.clear()
        self.assign_btn.setEnabled(True)

    def clear(self):
        self._file_id = None
        self.filename_label.setText("—")
        self.status_label.setText("—")
        self.path_label.setText("—")
        self.tag_list.clear()
        self.tag_input.clear()
        self.product_input.clear()
        self.variant_input.clear()
        self.assign_btn.setEnabled(False)

    def set_tag_suggestions(self, tags: list[str]):
        self.tag_suggestions.blockSignals(True)
        self.tag_suggestions.clear()
        self.tag_suggestions.addItem("Pick existing tag...")
        for tag in tags:
            self.tag_suggestions.addItem(tag)
        self.tag_suggestions.blockSignals(False)

    def _on_add_tag(self):
        tag = self.tag_input.text().strip()
        if tag and self._file_id:
            self.tag_added.emit(tag)
            self.tag_input.clear()

    def _on_suggestion_picked(self, tag: str):
        if tag and tag != "Pick existing tag..." and self._file_id:
            self.tag_added.emit(tag.strip())
            self.tag_suggestions.setCurrentIndex(0)

    def _on_assign(self):
        product = self.product_input.text().strip()
        variant = self.variant_input.text().strip()
        if product and variant and self._file_id:
            self.assign_requested.emit(product, variant)

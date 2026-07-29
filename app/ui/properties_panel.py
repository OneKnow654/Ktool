from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)


class PropertiesPanel(QWidget):
    tag_added = Signal(str)
    tag_removed = Signal(str)
    assign_requested = Signal(str, str)
    unassign_requested = Signal()
    rename_requested = Signal(str)
    bulk_rename_requested = Signal(str, str, bool, int)
    undo_requested = Signal()
    product_created = Signal(str, str)
    product_deleted = Signal(int)
    settings_changed = Signal()
    theme_changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._file_id = None
        self._selection_count = 0
        self._show_variant = False
        self._variants_by_name: dict[str, list[str]] = {}
        self._products: list[tuple] = []
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)

        self.tabs = QTabWidget()

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.info_tab = QWidget()
        scroll.setWidget(self.info_tab)
        self._build_info_tab()
        self.tabs.addTab(scroll, "Info")

        self.settings_tab = QWidget()
        self._build_settings_tab()
        self.tabs.addTab(self.settings_tab, "Settings")

        layout.addWidget(self.tabs)

    def _build_info_tab(self):
        layout = QVBoxLayout(self.info_tab)

        info_group = QGroupBox("File Info")
        info_form = QFormLayout(info_group)
        self.selection_label = QLabel("No selection")
        self.status_label = QLabel("—")
        self.size_label = QLabel("—")
        self.path_label = QLabel("—")
        self.path_label.setWordWrap(True)

        meta_widget = QWidget()
        meta_layout = QHBoxLayout(meta_widget)
        meta_layout.setContentsMargins(0, 0, 0, 0)
        meta_layout.addWidget(QLabel("Product:"))
        self.product_label = QLabel("—")
        self.product_label.setObjectName("infoInline")
        meta_layout.addWidget(self.product_label)
        meta_layout.addSpacing(16)
        meta_layout.addWidget(QLabel("Tags:"))
        self.tags_preview = QLabel("—")
        self.tags_preview.setObjectName("infoInline")
        self.tags_preview.setWordWrap(True)
        meta_layout.addWidget(self.tags_preview, 1)

        info_form.addRow("Selection:", self.selection_label)
        info_form.addRow("Status:", self.status_label)
        info_form.addRow("Size (W × H):", self.size_label)
        info_form.addRow(meta_widget)
        info_form.addRow("Path:", self.path_label)
        layout.addWidget(info_group)

        rename_group = QGroupBox("Rename")
        rename_layout = QVBoxLayout(rename_group)

        rename_row = QHBoxLayout()
        self.rename_input = QLineEdit()
        self.rename_input.setPlaceholderText("New filename...")
        self.rename_btn = QPushButton("Rename")
        rename_row.addWidget(self.rename_input)
        rename_row.addWidget(self.rename_btn)
        rename_layout.addLayout(rename_row)

        bulk_form = QFormLayout()
        self.bulk_prefix = QLineEdit()
        self.bulk_prefix.setPlaceholderText("Optional prefix")
        self.bulk_suffix = QLineEdit()
        self.bulk_suffix.setPlaceholderText("Optional suffix")
        self.bulk_numbered = QCheckBox("Add sequential number (_1, _2...)")
        self.bulk_start = QSpinBox()
        self.bulk_start.setMinimum(1)
        self.bulk_start.setValue(1)
        bulk_form.addRow("Prefix:", self.bulk_prefix)
        bulk_form.addRow("Suffix:", self.bulk_suffix)
        bulk_form.addRow(self.bulk_numbered)
        bulk_form.addRow("Start at:", self.bulk_start)
        rename_layout.addLayout(bulk_form)

        self.bulk_rename_btn = QPushButton("Bulk Rename Selection")
        rename_layout.addWidget(self.bulk_rename_btn)
        layout.addWidget(rename_group)

        actions_group = QGroupBox("Tags & Assign")
        actions_layout = QVBoxLayout(actions_group)

        self.actions_hint = QLabel("Actions apply to all selected images.")
        actions_layout.addWidget(self.actions_hint)

        tag_apply_row = QHBoxLayout()
        self.tag_picker = QComboBox()
        self.tag_picker.addItem("Select existing tag...")
        self.tag_apply_btn = QPushButton("Apply")
        tag_apply_row.addWidget(self.tag_picker)
        tag_apply_row.addWidget(self.tag_apply_btn)
        actions_layout.addLayout(tag_apply_row)

        actions_layout.addWidget(QLabel("Tags on current image:"))
        tag_list_row = QHBoxLayout()
        self.tag_list = QListWidget()
        self.tag_list.setMaximumHeight(80)
        tag_list_row.addWidget(self.tag_list)
        tag_btn_col = QVBoxLayout()
        self.tag_remove_btn = QPushButton("Remove")
        tag_btn_col.addWidget(self.tag_remove_btn)
        tag_btn_col.addStretch()
        tag_list_row.addLayout(tag_btn_col)
        actions_layout.addLayout(tag_list_row)

        assign_form = QFormLayout()
        self.product_combo = QComboBox()
        self.product_combo.addItem("Select product...", None)
        assign_form.addRow("Product:", self.product_combo)

        self.variant_row_label = QLabel("Variant:")
        self.variant_combo = QComboBox()
        self.variant_combo.addItem("(none)", "")
        assign_form.addRow(self.variant_row_label, self.variant_combo)
        actions_layout.addLayout(assign_form)

        btn_row1 = QHBoxLayout()
        self.assign_btn = QPushButton("Assign")
        self.unassign_btn = QPushButton("Unassign")
        btn_row1.addWidget(self.assign_btn)
        btn_row1.addWidget(self.unassign_btn)
        actions_layout.addLayout(btn_row1)

        self.undo_btn = QPushButton("Undo Last Action")
        actions_layout.addWidget(self.undo_btn)

        layout.addWidget(actions_group)
        layout.addStretch()

        self.rename_btn.clicked.connect(self._on_rename)
        self.rename_input.returnPressed.connect(self._on_rename)
        self.bulk_rename_btn.clicked.connect(self._on_bulk_rename)
        self.tag_apply_btn.clicked.connect(self._on_apply_existing_tag)
        self.tag_remove_btn.clicked.connect(self._on_remove_tag)
        self.product_combo.currentIndexChanged.connect(self._on_product_changed)
        self.product_combo.currentIndexChanged.connect(self._update_assign_enabled)
        self.assign_btn.clicked.connect(self._on_assign)
        self.unassign_btn.clicked.connect(self.unassign_requested.emit)
        self.undo_btn.clicked.connect(self.undo_requested.emit)

    def _build_settings_tab(self):
        layout = QVBoxLayout(self.settings_tab)

        theme_group = QGroupBox("Appearance")
        theme_form = QFormLayout(theme_group)
        from app.ui.themes import theme_names

        self.theme_combo = QComboBox()
        for name in theme_names():
            self.theme_combo.addItem(name)
        theme_form.addRow("Theme:", self.theme_combo)
        layout.addWidget(theme_group)

        self.show_variant_cb = QCheckBox("Show variant field in Tags & Assign panel")
        self.show_variant_cb.toggled.connect(self._on_show_variant_toggled)
        layout.addWidget(self.show_variant_cb)

        create_group = QGroupBox("Create Product")
        create_form = QFormLayout(create_group)
        self.new_product_name = QLineEdit()
        self.new_product_sku = QLineEdit()
        self.new_product_sku.setPlaceholderText("Optional")
        create_form.addRow("Name:", self.new_product_name)
        create_form.addRow("SKU:", self.new_product_sku)
        self.create_product_btn = QPushButton("Create Product")
        create_form.addRow(self.create_product_btn)
        layout.addWidget(create_group)

        delete_group = QGroupBox("Delete Product")
        delete_form = QFormLayout(delete_group)
        self.delete_product_combo = QComboBox()
        self.delete_product_combo.addItem("Select product...", None)
        delete_form.addRow("Product:", self.delete_product_combo)
        self.delete_product_btn = QPushButton("Delete Product")
        delete_form.addRow(self.delete_product_btn)
        layout.addWidget(delete_group)

        tag_group = QGroupBox("Tag Management")
        tag_form = QFormLayout(tag_group)

        self.tag_input = QLineEdit()
        self.tag_input.setPlaceholderText("Create new tag...")
        self.tag_create_btn = QPushButton("Add Tag")

        tag_row = QHBoxLayout()
        tag_row.addWidget(self.tag_input)
        tag_row.addWidget(self.tag_create_btn)

        tag_form.addRow(tag_row)

        layout.addWidget(tag_group)

        layout.addStretch()

        self.create_product_btn.clicked.connect(self._on_create_product)
        self.delete_product_btn.clicked.connect(self._on_delete_product)
        self.theme_combo.currentTextChanged.connect(self._on_theme_changed)
        self.tag_create_btn.clicked.connect(self._on_create_tag)
        self.tag_input.returnPressed.connect(self._on_create_tag)

    def set_theme(self, theme_name: str):
        idx = self.theme_combo.findText(theme_name)
        if idx >= 0:
            self.theme_combo.blockSignals(True)
            self.theme_combo.setCurrentIndex(idx)
            self.theme_combo.blockSignals(False)

    def set_show_variant(self, enabled: bool):
        self._show_variant = enabled
        self.show_variant_cb.blockSignals(True)
        self.show_variant_cb.setChecked(enabled)
        self.show_variant_cb.blockSignals(False)
        self.variant_row_label.setVisible(enabled)
        self.variant_combo.setVisible(enabled)

    def set_variants_map(self, variants_by_name: dict[str, list[str]]):
        self._variants_by_name = variants_by_name
        self._reload_variants()

    def set_products(self, products: list[tuple]):
        self._products = products
        current = self.product_combo.currentData()

        self.product_combo.blockSignals(True)
        self.product_combo.clear()
        self.product_combo.addItem("Select product...", None)
        for product in products:
            pid, name, sku = product[0], product[1], product[2]
            label = name if not sku else f"{name} ({sku})"
            self.product_combo.addItem(label, name)
        if current:
            idx = self.product_combo.findData(current)
            if idx >= 0:
                self.product_combo.setCurrentIndex(idx)
        self.product_combo.blockSignals(False)

        self.delete_product_combo.blockSignals(True)
        self.delete_product_combo.clear()
        self.delete_product_combo.addItem("Select product...", None)
        for product in products:
            pid, name, sku = product[0], product[1], product[2]
            label = name if not sku else f"{name} ({sku})"
            self.delete_product_combo.addItem(label, pid)
        self.delete_product_combo.blockSignals(False)

        self._reload_variants()

    def set_tag_suggestions(self, tags: list[str]):
        self.tag_picker.blockSignals(True)
        self.tag_picker.clear()
        self.tag_picker.addItem("Select existing tag...")
        for tag in tags:
            self.tag_picker.addItem(tag)
        self.tag_picker.blockSignals(False)

    def set_file(
        self,
        file_record,
        tags: list[str],
        width: int | None = None,
        height: int | None = None,
        selection_count: int = 1,
    ):
        self._selection_count = selection_count

        if selection_count > 1:
            self.selection_label.setText(f"{selection_count} images selected")
            self.actions_hint.setText(
                f"Actions apply to all {selection_count} selected images."
            )
            self.rename_input.setPlaceholderText("Use bulk rename below")
            self.rename_input.clear()
            self.rename_btn.setEnabled(False)
            self.bulk_rename_btn.setEnabled(True)
        else:
            self.selection_label.setText("1 image selected")
            self.actions_hint.setText("Actions apply to all selected images.")
            self.rename_btn.setEnabled(True)
            self.bulk_rename_btn.setEnabled(False)

        if not file_record:
            self.clear()
            return

        self._file_id = file_record[0]
        if selection_count <= 1:
            self.rename_input.setText(file_record[1] or "")
        self.status_label.setText(file_record[5] or "unassigned")
        self.path_label.setText(file_record[3] or "—")
        if width and height:
            self.size_label.setText(f"{width} × {height} px")
        elif width or height:
            self.size_label.setText(f"{width or '?'} × {height or '?'} px")
        else:
            self.size_label.setText("—")
        self.product_label.setText(str(file_record[6] or "—"))

        self.tag_list.clear()
        for tag in tags:
            self.tag_list.addItem(tag)
        self.tags_preview.setText(", ".join(tags) if tags else "—")

        self.assign_btn.setEnabled(self.product_combo.currentData() is not None)
        self.unassign_btn.setEnabled(bool(file_record[6]))
        self.undo_btn.setEnabled(True)

    def clear(self):
        self._file_id = None
        self._selection_count = 0
        self.selection_label.setText("No selection")
        self.status_label.setText("—")
        self.path_label.setText("—")
        self.size_label.setText("—")
        self.product_label.setText("—")
        self.tags_preview.setText("—")
        self.tag_list.clear()
        self.tag_input.clear()
        self.rename_input.clear()
        self.assign_btn.setEnabled(False)
        self.unassign_btn.setEnabled(False)
        self.undo_btn.setEnabled(False)
        self.rename_btn.setEnabled(False)
        self.bulk_rename_btn.setEnabled(False)

    def _reload_variants(self):
        product_name = self.product_combo.currentData()
        self.variant_combo.blockSignals(True)
        self.variant_combo.clear()
        self.variant_combo.addItem("(none)", "")

        if product_name:
            for variant_name in self._variants_by_name.get(product_name, []):
                self.variant_combo.addItem(variant_name, variant_name)

        self.variant_combo.blockSignals(False)

    def _on_product_changed(self):
        self._reload_variants()

    def _update_assign_enabled(self):
        self.assign_btn.setEnabled(self.product_combo.currentData() is not None)

    def _on_rename(self):
        name = self.rename_input.text().strip()
        if name and self._selection_count <= 1:
            self.rename_requested.emit(name)

    def _on_bulk_rename(self):
        prefix = self.bulk_prefix.text()
        suffix = self.bulk_suffix.text()
        numbered = self.bulk_numbered.isChecked()
        start = self.bulk_start.value()
        self.bulk_rename_requested.emit(prefix, suffix, numbered, start)

    def _on_create_tag(self):
        tag = self.tag_input.text().strip()
        if tag:
            self.tag_added.emit(tag)
            self.tag_input.clear()

    def _on_apply_existing_tag(self):
        tag = self.tag_picker.currentText()
        if tag and tag != "Select existing tag...":
            self.tag_added.emit(tag)
            self.tag_picker.setCurrentIndex(0)

    def _on_remove_tag(self):
        item = self.tag_list.currentItem()
        if item:
            self.tag_removed.emit(item.text())

    def _on_assign(self):
        product = self.product_combo.currentData()
        if not product:
            return
        variant = ""
        if self._show_variant:
            variant = self.variant_combo.currentData() or ""
        self.assign_requested.emit(product, variant)

    def _on_create_product(self):
        name = self.new_product_name.text().strip()
        sku = self.new_product_sku.text().strip()
        if name:
            self.product_created.emit(name, sku)
            self.new_product_name.clear()
            self.new_product_sku.clear()

    def _on_delete_product(self):
        product_id = self.delete_product_combo.currentData()
        if product_id:
            self.product_deleted.emit(product_id)

    def _on_show_variant_toggled(self, checked: bool):
        self._show_variant = checked
        self.variant_row_label.setVisible(checked)
        self.variant_combo.setVisible(checked)
        self.settings_changed.emit()

    def _on_theme_changed(self, theme_name: str):
        if theme_name:
            self.theme_changed.emit(theme_name)

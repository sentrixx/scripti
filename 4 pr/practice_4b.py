import os
from pathlib import Path

import PyQt5
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QComboBox,
    QCheckBox, QPushButton, QFileDialog, QMessageBox,
    QShortcut, QSpinBox, QTextEdit, QFormLayout, QHBoxLayout, QVBoxLayout
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("экспорт слоя")
        self.resize(520, 430)
        self._build_ui()

    def _build_ui(self):
        self.input_layer = QLineEdit("regions_2024")
        self.input_file = QLineEdit()
        self.button_browse = QPushButton("обзор…")
        self.button_browse.clicked.connect(self._choose_file)

        self.shortcut_open = QShortcut(QKeySequence("Ctrl+O"), self)
        self.shortcut_open.activated.connect(self._choose_file)

        file_row = QHBoxLayout()
        file_row.addWidget(self.input_file)
        file_row.addWidget(self.button_browse)

        self.combo_format = QComboBox()
        self.combo_format.addItems(["geojson", "shapefile", "gpkg"])
        self.check_selected = QCheckBox("только выбранные объекты")

        self.spin_segments = QSpinBox()
        self.spin_segments.setRange(0, 20)
        self.spin_segments.setValue(0)

        form = QFormLayout()
        form.addRow("слой", self.input_layer)
        form.addRow("файл", file_row)
        form.addRow("формат", self.combo_format)
        form.addRow(self.check_selected)
        form.addRow("сглаживание, сегментов", self.spin_segments)

        self.preview = QTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setFixedHeight(120)

        self.button_export = QPushButton("экспорт")
        self.button_close = QPushButton("закрыть")
        self.button_export.clicked.connect(self._export)
        self.button_close.clicked.connect(self.close)

        buttons = QHBoxLayout()
        buttons.addStretch()
        buttons.addWidget(self.button_export)
        buttons.addWidget(self.button_close)

        self.label_hint = QLabel()
        self.label_hint.setWordWrap(True)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(QLabel("предпросмотр задания"))
        layout.addWidget(self.preview)
        layout.addStretch()
        layout.addLayout(buttons)
        layout.addWidget(self.label_hint)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.input_file.textChanged.connect(self._update_hint)
        self.combo_format.currentIndexChanged.connect(self._update_hint)
        self.check_selected.stateChanged.connect(self._update_hint)

        self.input_layer.textChanged.connect(self._update_preview)
        self.input_file.textChanged.connect(self._update_preview)
        self.combo_format.currentIndexChanged.connect(self._update_preview)
        self.check_selected.stateChanged.connect(self._update_preview)
        self.spin_segments.valueChanged.connect(self._update_preview)

        self._update_hint()
        self._update_preview()

    def _choose_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "куда сохранить слой", "", "все файлы (*)")
        # pri otmene ostavlyaem stariy put'
        if path:
            self.input_file.setText(path)

    def _update_hint(self):
        mode = "только выбранные" if self.check_selected.isChecked() else "все объекты"
        path = self.input_file.text().strip() or "файл не выбран"
        self.label_hint.setText(f"{self.combo_format.currentText()} - {mode}, {path}")

    def _update_preview(self):
        layer = self.input_layer.text()
        path = self.input_file.text().strip() or "файл не выбран"
        mode = "только выбранные" if self.check_selected.isChecked() else "все объекты"
        segments = self.spin_segments.value() or "без сглаживания"

        text = "\n".join([
            f"экспорт - {layer} → {path}",
            f"формат - {self.combo_format.currentText()}",
            f"объекты - {mode}",
            f"сглаживание - {segments}"
        ])
        self.preview.setPlainText(text)
        self.button_export.setEnabled(bool(layer.strip()))

    def _export(self):
        path = self.input_file.text().strip()
        if not path:
            QMessageBox.warning(self, "предупреждение", "выберите файл для экспорта")
            return

        selected = "да" if self.check_selected.isChecked() else "нет"
        text = "\n".join([
            f"слой - {self.input_layer.text()}",
            f"файл - {path}",
            f"формат - {self.combo_format.currentText()}",
            f"только выбранные - {selected}"
        ])
        QMessageBox.information(self, "параметры экспорта", text)

    # knopka i krestik vyzyvayut odin metod
    def closeEvent(self, event):
        answer = QMessageBox.question(
            self, "выход", "закрыть окно экспорта?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if answer == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    # put' k plaginu windows
    plugins = Path(PyQt5.__file__).parent / "Qt5" / "plugins" / "platforms"
    if (plugins / "qwindows.dll").is_file():
        os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = str(plugins)

    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()

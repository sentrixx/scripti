import os
from pathlib import Path
from math import isfinite

import PyQt5
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QFormLayout, QHBoxLayout, QVBoxLayout
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("калькулятор площади и объёма")
        self.resize(400, 400)
        self._build_ui()

    def _build_ui(self):
        self.combo_units = QComboBox()
        self.combo_units.addItems(["метры", "сантиметры", "километры"])
        self.input_length = QLineEdit()
        self.input_width = QLineEdit()
        self.input_height = QLineEdit()

        form = QFormLayout()
        form.addRow("единицы измерения", self.combo_units)
        form.addRow("длина (м)", self.input_length)
        form.addRow("ширина (м)", self.input_width)
        form.addRow("высота (м)", self.input_height)

        self.button_area = QPushButton("посчитать площадь")
        self.button_volume = QPushButton("посчитать объём")
        self.button_area.clicked.connect(self._calculate_area)
        self.button_volume.clicked.connect(self._calculate_volume)

        buttons = QHBoxLayout()
        buttons.addWidget(self.button_area)
        buttons.addWidget(self.button_volume)

        self.label_result = QLabel("результат")
        self.label_result.setWordWrap(True)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addLayout(buttons)
        layout.addWidget(self.label_result)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def _unit(self):
        units = ["м", "см", "км"]
        return units[self.combo_units.currentIndex()]

    def _number(self, field):
        value = float(field.text().replace(",", "."))
        if not isfinite(value):
            raise ValueError
        return value

    def _calculate_area(self):
        try:
            length = self._number(self.input_length)
            width = self._number(self.input_width)
            # vysotu mozhno ne vvodit'
            if self.input_height.text().strip():
                self._number(self.input_height)
            area = length * width
            if not isfinite(area):
                raise ValueError
            self.label_result.setText(f"площадь {area:.2f} кв.{self._unit()}")
        except ValueError:
            self.label_result.setText("введите длину и ширину числами, высоту можно не указывать")

    def _calculate_volume(self):
        try:
            length = self._number(self.input_length)
            width = self._number(self.input_width)
            height = self._number(self.input_height)
            volume = length * width * height
            if not isfinite(volume):
                raise ValueError
            self.label_result.setText(f"объём {volume:.2f} куб.{self._unit()}")
        except ValueError:
            self.label_result.setText("введите длину, ширину и высоту числами")


if __name__ == "__main__":
    # put' k plaginu windows
    plugins = Path(PyQt5.__file__).parent / "Qt5" / "plugins" / "platforms"
    if (plugins / "qwindows.dll").is_file():
        os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = str(plugins)

    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()

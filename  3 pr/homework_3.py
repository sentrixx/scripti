import os
from pathlib import Path

import PyQt5
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLineEdit, QComboBox, QSpinBox,
    QCheckBox, QPushButton, QTextEdit, QFormLayout, QHBoxLayout, QVBoxLayout
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("параметры проекта")
        self._build_ui()

    def _build_ui(self):
        self.name = QLineEdit()
        self.author = QLineEdit()
        self.crs = QLineEdit()
        self.units = QComboBox()
        self.units.addItems(["метры", "градусы"])
        self.limit = QSpinBox()
        self.limit.setRange(0, 1000000)
        self.history = QCheckBox()
        self._defaults()

        form = QFormLayout()
        form.addRow("название проекта", self.name)
        form.addRow("автор", self.author)
        form.addRow("система координат (crs)", self.crs)
        form.addRow("единицы измерения", self.units)
        form.addRow("максимальное число объектов", self.limit)
        form.addRow("сохранять историю операций", self.history)

        self.button_save = QPushButton("сохранить")
        self.button_clear = QPushButton("очистить")
        self.button_save.clicked.connect(self._save)
        self.button_clear.clicked.connect(self._clear)

        buttons = QHBoxLayout()
        buttons.addWidget(self.button_save)
        buttons.addWidget(self.button_clear)

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addLayout(buttons)
        layout.addWidget(self.output)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def _defaults(self):
        self.name.clear()
        self.author.clear()
        self.crs.setText("EPSG:4326")
        self.units.setCurrentIndex(0)
        self.limit.setValue(10000)
        self.history.setChecked(True)

    def _clear(self):
        self._defaults()
        self.output.setPlainText("поля очищены")

    def _save(self):
        name = self.name.text().strip()
        if not name:
            self.output.setPlainText("введите название проекта")
            return

        history = "да" if self.history.isChecked() else "нет"
        text = (
            f"название проекта {name}\n"
            f"автор {self.author.text()}\n"
            f"crs {self.crs.text()}\n"
            f"единицы измерения {self.units.currentText()}\n"
            f"максимальное число объектов {self.limit.value()}\n"
            f"сохранять историю {history}"
        )

        # sohranyaem ryadom so skriptom
        path = Path(__file__).with_name("project_settings.txt")
        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
            self.output.setPlainText("настройки сохранены\n\n" + text)
        except OSError:
            self.output.setPlainText("не удалось сохранить файл")


if __name__ == "__main__":
    # put' k plaginu windows
    plugins = Path(PyQt5.__file__).parent / "Qt5" / "plugins" / "platforms"
    if (plugins / "qwindows.dll").is_file():
        os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = str(plugins)

    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()

# Практика 2-Б. Калькулятор с единицами измерения

from math import isfinite
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit, QPushButton, QComboBox


def get_unit():
    unit = combo_units.currentText()
    if unit == "метры":
        return "м"
    elif unit == "сантиметры":
        return "см"
    else:
        return "км"


def read_number(field):
    return float(field.text().replace(",", "."))


def calculate_area():
    try:
        length = read_number(input_length)
        width = read_number(input_width)

        if input_height.text().strip():
            read_number(input_height)

        area = length * width
        if isfinite(area):
            result.setText(f"Площадь: {area:.2f} кв.{get_unit()}")
        else:
            result.setText("Ошибка: проверьте введённые числа!")
    except ValueError:
        result.setText("Ошибка: заполните длину и ширину. Во всех полях допустимы только числа!")


def calculate_volume():
    try:
        length = read_number(input_length)
        width = read_number(input_width)
        height = read_number(input_height)

        volume = length * width * height
        if isfinite(volume):
            result.setText(f"Объём: {volume:.2f} куб.{get_unit()}")
        else:
            result.setText("Ошибка: проверьте введённые числа!")
    except ValueError:
        result.setText("Ошибка: введите длину, ширину и высоту числами!")


app = QApplication([])
window = QMainWindow()
window.setWindowTitle("Калькулятор площади и объёма")
window.resize(400, 425)

label_units = QLabel("Единицы измерения:", window)
label_units.move(25, 10)
label_units.resize(220, 25)

combo_units = QComboBox(window)
combo_units.addItems(["метры", "сантиметры", "километры"])
combo_units.move(25, 40)
combo_units.resize(210, 30)

label_length = QLabel("Длина:", window)
label_length.move(25, 105)
label_length.resize(110, 30)

input_length = QLineEdit(window)
input_length.move(145, 105)
input_length.resize(230, 30)

label_width = QLabel("Ширина:", window)
label_width.move(25, 160)
label_width.resize(110, 30)

input_width = QLineEdit(window)
input_width.move(145, 160)
input_width.resize(230, 30)

label_height = QLabel("Высота:", window)
label_height.move(25, 215)
label_height.resize(110, 30)

input_height = QLineEdit(window)
input_height.move(145, 215)
input_height.resize(230, 30)

button_area = QPushButton("Посчитать площадь", window)
button_area.move(20, 280)
button_area.resize(175, 35)
button_area.clicked.connect(calculate_area)

button_volume = QPushButton("Посчитать объём", window)
button_volume.move(205, 280)
button_volume.resize(175, 35)
button_volume.clicked.connect(calculate_volume)

result = QLabel("Результат:", window)
result.move(25, 330)
result.resize(350, 80)
result.setWordWrap(True)

window.show()
app.exec_()
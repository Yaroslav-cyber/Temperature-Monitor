import sys
import random

from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton
)
from PyQt6.QtCore import QTimer
import pyqtgraph as pg


class TemperatureMonitor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temperature Monitor")
        self.resize(700, 400)

        # ===== Дані =====
        self.data = []
        self.step = 0

        # ===== Layout =====
        main_layout = QVBoxLayout(self)
        button_layout = QHBoxLayout()

        # ===== Графік =====
        self.plot = pg.PlotWidget(title="Температура в реальному часі")
        self.plot.setLabel("left", "Температура (°C)")
        self.plot.setLabel("bottom", "Час (кроки)")
        self.plot.showGrid(x=True, y=True)

        self.curve = self.plot.plot(
            pen=pg.mkPen(color="orange", width=2)
        )

        # ===== Кнопки =====
        self.btn_start = QPushButton("Start")
        self.btn_stop = QPushButton("Stop")
        self.btn_clear = QPushButton("Clear")

        button_layout.addWidget(self.btn_start)
        button_layout.addWidget(self.btn_stop)
        button_layout.addWidget(self.btn_clear)

        main_layout.addWidget(self.plot)
        main_layout.addLayout(button_layout)

        # ===== Таймер =====
        self.timer = QTimer()
        self.timer.setInterval(500)  # 500 мс
        self.timer.timeout.connect(self.update_data)

        # ===== Сигнали =====
        self.btn_start.clicked.connect(self.start)
        self.btn_stop.clicked.connect(self.stop)
        self.btn_clear.clicked.connect(self.clear)

    # =========================
    # Логіка
    # =========================
    def update_data(self):
        temperature = random.uniform(20, 30)
        self.data.append(temperature)
        self.step += 1

        self.curve.setData(self.data)

        # Автоскрол графіка
        self.plot.setXRange(
            max(0, self.step - 50),
            self.step
        )

    def start(self):
        if not self.timer.isActive():
            self.timer.start()

    def stop(self):
        self.timer.stop()

    def clear(self):
        self.timer.stop()
        self.data.clear()
        self.step = 0

        #Неправильный вариант
        #self.curve.clear()

        #Правильный вариант
        #Обновляем данные
        self.curve.setData([])

        #Сброс диапазонов осей
        self.plot.enableAutoRange()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TemperatureMonitor()
    window.show()
    sys.exit(app.exec())
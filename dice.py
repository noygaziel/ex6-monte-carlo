import os

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QWidget
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class DiceWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dice Rolling Distribution")
        self.setObjectName("dice_window")
        self.setGeometry(100, 100, 850, 480)

        # how many times each sum appeared: index 0 is sum 2, index 10 is sum 12
        self.counters = np.zeros(11)

        # load all the dice pictures once: index 0 is dice 1, index 5 is dice 6
        size = 70
        keep = Qt.KeepAspectRatio
        smooth = Qt.SmoothTransformation
        self.pictures = [
            QPixmap("Dice-Images/Dice-1.png").scaled(size, size, keep, smooth),
            QPixmap("Dice-Images/Dice-2.png").scaled(size, size, keep, smooth),
            QPixmap("Dice-Images/Dice-3.png").scaled(size, size, keep, smooth),
            QPixmap("Dice-Images/Dice-4.png").scaled(size, size, keep, smooth),
            QPixmap("Dice-Images/Dice-5.png").scaled(size, size, keep, smooth),
            QPixmap("Dice-Images/Dice-6.png").scaled(size, size, keep, smooth),
        ]

        self.create_controls()
        self.create_graph()

    def create_controls(self):
        self.throw_button = QPushButton("Throw the Dice", self)
        self.throw_button.setObjectName("throw_button")
        self.throw_button.setCursor(Qt.PointingHandCursor)
        self.throw_button.setGeometry(20, 30, 160, 40)
        self.throw_button.clicked.connect(self.throw_dice)

        self.reset_button = QPushButton("Start Over", self)
        self.reset_button.setObjectName("reset_button")
        self.reset_button.setCursor(Qt.PointingHandCursor)
        self.reset_button.setGeometry(20, 80, 160, 40)
        self.reset_button.clicked.connect(self.start_over)

        # the two dice pictures are shown inside labels
        self.left_dice = QLabel(self)
        self.left_dice.setGeometry(20, 140, 70, 70)
        self.right_dice = QLabel(self)
        self.right_dice.setGeometry(110, 140, 70, 70)

    def create_graph(self):
        self.figure = Figure(layout='constrained')
        self.ax = self.figure.add_subplot()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(200, 20, 630, 440)
        self.draw_graph()

    def throw_dice(self):
        # two random numbers between 1 and 6
        first, second = np.random.randint(1, 7, 2)
        self.left_dice.setPixmap(self.pictures[first - 1])
        self.right_dice.setPixmap(self.pictures[second - 1])

        # sum 2 is in index 0, so subtract 2
        self.counters[first + second - 2] += 1
        self.draw_graph()

    def start_over(self):
        self.counters = np.zeros(11)
        self.left_dice.clear()
        self.right_dice.clear()
        self.draw_graph()

    def draw_graph(self):
        # clear the same ax and draw everything again
        self.ax.clear()
        sums = np.arange(2, 13)
        self.ax.bar(sums, self.counters, color='#2563eb')
        self.ax.set_xticks(sums)
        self.ax.set_title("Dice Sum Distribution")
        self.ax.set_xlabel("Sum of Dice")
        self.ax.set_ylabel("Frequency")
        self.ax.grid(True, alpha=0.3)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.canvas.draw()


if __name__ == "__main__":
    app = QApplication()

    # load the design file
    qss_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.qss")
    with open(qss_path, "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())

    window = DiceWindow()
    window.show()
    app.exec()

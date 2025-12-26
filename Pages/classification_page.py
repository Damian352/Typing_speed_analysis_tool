from PyQt6 import QtCore
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton


class ClassificationPage(QWidget):
    def __init__(self, app_window):
        super().__init__()
        self.app_window = app_window

        layout = QVBoxLayout()
        label = QLabel("This is a Classification Page!")
        label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        btn_acq = QPushButton("Acquisition App")
        btn_acq.clicked.connect(self.app_window.show_acquisition)

        btn_home = QPushButton("Home Page")
        btn_home.clicked.connect(self.app_window.show_home)

        layout.addWidget(btn_acq)
        layout.addWidget(btn_home)

        self.setLayout(layout)

from PyQt6 import QtCore
from PyQt6.QtWidgets import QWidget, QPushButton, QVBoxLayout, QLabel


class HomePage(QWidget):
    def __init__(self, app_window):
        super().__init__()
        self.app_window = app_window

        layout = QVBoxLayout()

        label = QLabel("This is a Home Page!")
        label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        btn_acq = QPushButton("Acquisition App")
        btn_acq.clicked.connect(self.app_window.show_acquisition)

        btn_clas = QPushButton("Classification App")
        btn_clas.clicked.connect(self.app_window.show_classification)

        btn_acc = QPushButton("Classification accuracy test")
        btn_acc.clicked.connect(self.app_window.show_accuracy_result)

        layout.addWidget(btn_acq)
        layout.addWidget(btn_clas)
        layout.addWidget(btn_acc)

        self.setLayout(layout)

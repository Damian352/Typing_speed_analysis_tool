from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton


class AcquisitionPage(QWidget):
    def __init__(self, app_window):
        super().__init__()
        self.app_window = app_window

        layout = QVBoxLayout()
        layout.addWidget(QLabel("This is an Acquisition Page!"))

        btn_clas = QPushButton("Classification App")
        btn_clas.clicked.connect(self.app_window.show_classification)

        btn_home = QPushButton("Home Page")
        btn_home.clicked.connect(self.app_window.show_home)

        layout.addWidget(btn_clas)
        layout.addWidget(btn_home)

        self.setLayout(layout)

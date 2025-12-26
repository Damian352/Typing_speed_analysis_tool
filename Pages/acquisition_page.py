from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, QTextEdit
from PyQt6 import QtCore

from Utils.arrays import TEST_TEXTS
from Dialogs.acquisition_username_dialog import AcquisitionUsernameDialog
import random

class AcquisitionPage(QWidget):
    def __init__(self, app_window):
        super().__init__()
        self.app_window = app_window
        self.generate_layout()
        self.template_text_index = 0
        self.username = None
        self.template_text = TEST_TEXTS[self.template_text_index]
        self.generate_and_update_text()
    def generate_layout(self):

        layout = QVBoxLayout()

        self.template_label = QLabel()
        self.template_input = QTextEdit()

        self.template_input.setFocus()
        self.template_input.setPlaceholderText("Type the text written above here.")

        self.template_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        btn_clas = QPushButton("Classification App")
        btn_clas.clicked.connect(self.app_window.show_classification)

        btn_home = QPushButton("Home Page")
        btn_home.clicked.connect(self.app_window.show_home)

        btn_text = QPushButton("Generate test text")
        btn_text.clicked.connect(self.generate_and_update_text)

        layout.addWidget(self.template_label)
        layout.addWidget(self.template_input)
        layout.addWidget(btn_clas)
        layout.addWidget(btn_home)
        layout.addWidget(btn_text)

        self.setLayout(layout)

    def generate_new_template_text_index(self):
        length = len(TEST_TEXTS)
        new_text_index = self.template_text_index
        while new_text_index == self.template_text_index:
            new_text_index = random.randint(0, length - 1)
        self.template_text_index = new_text_index

    def set_new_template_text_and_label(self):
        self.template_text = TEST_TEXTS[self.template_text_index]
        self.template_label.setText(self.template_text)

    def generate_and_update_text(self):
        self.generate_new_template_text_index()
        self.set_new_template_text_and_label()

    def validate_text(self):
        # self.template_input.setStyleSheet("background-color: #ddffff;")
        pass


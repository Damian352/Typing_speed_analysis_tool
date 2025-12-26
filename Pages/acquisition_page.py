import json
from dataclasses import asdict

from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton, QTextEdit, QDialog, QDialogButtonBox
from PyQt6 import QtCore

from Acquisition.result import KeyEvent, Result
from Dialogs.acquisition_successful_dialog import AcquisitionSuccessfulDialog
from Utils.arrays import TEST_TEXTS
from Dialogs.acquisition_username_dialog import AcquisitionUsernameDialog
import random

from Utils.enums import EventType
from Utils.json_loader import JsonLoader


class AcquisitionPage(QWidget):
    def __init__(self, app_window):
        super().__init__()
        self.app_window = app_window
        self.generate_layout()
        self.username = AcquisitionUsernameDialog().open_input_dialog()
        self.template_text_index = 0
        self.template_text = TEST_TEXTS[self.template_text_index]
        self.last_registered_input = None
        self.generate_and_update_text()
        self.assign_behavior()
        self.is_text_valid = True
        self.result = Result(self.username, [])
        self.complete = False
        self.active_keys = {}
    def generate_layout(self):

        layout = QVBoxLayout()

        self.template_label = QLabel()
        self.template_input = QTextEdit()

        self.template_input.setFocus()
        self.template_input.setPlaceholderText("Type the text written above here.")

        self.template_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.btn_clas = QPushButton("Classification App")

        self.btn_home = QPushButton("Home Page")

        self.btn_text = QPushButton("Generate test text")

        layout.addWidget(self.template_label)
        layout.addWidget(self.template_input)
        layout.addWidget(self.btn_clas)
        layout.addWidget(self.btn_home)
        layout.addWidget(self.btn_text)

        self.setLayout(layout)

    def assign_behavior(self):
        self.btn_clas.clicked.connect(self.app_window.show_classification)
        self.btn_home.clicked.connect(self.app_window.show_home)
        self.btn_text.clicked.connect(self.generate_and_update_text)
        self.template_input.textChanged.connect(self.validate_text)
        self.template_input.installEventFilter(self)
    def eventFilter(self, obj, event):
        if obj is self.template_input:
            if event.type() == QtCore.QEvent.Type.KeyPress:
                self.on_key_press(event)
            elif event.type() == QtCore.QEvent.Type.KeyRelease:
                self.on_key_release(event)
        return super().eventFilter(obj, event)

    def on_key_press(self, event):
        if self.is_text_valid:
            timestamp = QtCore.QTime.currentTime().msecsSinceStartOfDay()
            key = event.text()
            press_event = KeyEvent(key, EventType.PRESS, timestamp)
            self.result.events.append(press_event)

            self.active_keys[key] = press_event

    def on_key_release(self, event):
        key = event.text()
        timestamp = QtCore.QTime.currentTime().msecsSinceStartOfDay()

        if key in self.active_keys:
            release_event = KeyEvent(key, EventType.RELEASE, timestamp)
            self.result.events.append(release_event)
            del self.active_keys[key]

        if self.complete and self.is_text_valid:
            self.send_result()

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
        input = self.template_input.toPlainText()
        input_length = len(input)
        template = self.template_text
        if template[:input_length] == input:
            self.is_text_valid = True
        else:
            self.is_text_valid = False

        if template == input:
            self.complete = True


        self.update_input_color()

    def send_result(self):
        print(self.result)
        AcquisitionSuccessfulDialog().exec()
        JsonLoader().save_result_json(self.result, "Data/result.json")
    def update_input_color(self):
        if self.is_text_valid:
            self.template_input.setStyleSheet("background-color: #FFFFFF;")
        else:
            self.template_input.setStyleSheet("background-color: #F8696B;")
        if self.is_text_valid and self.complete:
            self.template_input.setStyleSheet("background-color: #63BE7B")

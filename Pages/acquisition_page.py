import json
from dataclasses import asdict

from PyQt6.QtCore import QObject, pyqtSignal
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
    acquisition_finished = pyqtSignal(Result)
    def __init__(self, app_window, username):
        super().__init__()
        self.app_window = app_window
        self.generate_layout()
        self.username = username
        self.template_text_index = 0

        self.template_text = TEST_TEXTS[self.template_text_index]
        self.last_registered_input = None
        self.generate_and_update_text()
        self.assign_behavior()
        self.is_text_valid = True
        self.result = Result(self.username, [])
        self.complete = False
        self.active_keys = {}

    def restart(self, username=None):
        if username is not None:
            self.username = username
        self.template_text_index = 0

        self.template_text = TEST_TEXTS[self.template_text_index]
        self.last_registered_input = None
        self.generate_and_update_text()
        self.assign_behavior()
        self.is_text_valid = True
        self.result = Result(self.username, [])
        self.complete = False
        self.active_keys = {}
        self.update_input_color()
    def generate_layout(self):

        layout = QVBoxLayout()

        self.template_label = QLabel()
        self.template_input = QTextEdit()

        self.template_input.setFocus()
        self.template_input.setPlaceholderText("Type the text written above here.")

        self.template_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.template_label.setWordWrap(True)

        self.btn_home = QPushButton("Home Page")

        self.btn_text = QPushButton("Generate new text")

        layout.addWidget(self.template_label)
        layout.addWidget(self.template_input)
        layout.addWidget(self.btn_home)
        layout.addWidget(self.btn_text)

        self.setLayout(layout)

    def assign_behavior(self):
        self.btn_home.clicked.connect(self.app_window.show_home)
        self.btn_text.clicked.connect(self.generate_and_update_text)
        self.template_input.setUndoRedoEnabled(False)
        self.template_input.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.NoContextMenu)
        self.template_input.textChanged.connect(self.validate_text)
        self.template_input.installEventFilter(self)

    def eventFilter(self, obj, event):
        if obj is self.template_input and event.type() == QtCore.QEvent.Type.KeyPress:
            key = event.key()
            if event.modifiers() & QtCore.Qt.KeyboardModifier.ControlModifier:
                if key in (QtCore.Qt.Key.Key_C, QtCore.Qt.Key.Key_X, QtCore.Qt.Key.Key_V):
                    return True
            if key == QtCore.Qt.Key.Key_Backspace:
                if self.is_text_valid:
                    return True
                else:
                    return False
            else:
                self.on_key_press(event)
                return False

        elif obj is self.template_input and event.type() == QtCore.QEvent.Type.KeyRelease:
            self.on_key_release(event)
            return False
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
        self.template_input.clear()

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
        self.acquisition_finished.emit(self.result)
    def update_input_color(self):
        if self.is_text_valid:
            self.template_input.setStyleSheet("background-color: #FFFFFF;")
        else:
            self.template_input.setStyleSheet("background-color: #F8696B;")
        if self.is_text_valid and self.complete:
            self.template_input.setStyleSheet("background-color: #63BE7B")

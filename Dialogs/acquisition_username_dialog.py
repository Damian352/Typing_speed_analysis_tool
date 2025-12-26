from PyQt6.QtWidgets import QInputDialog


class AcquisitionUsernameDialog(QInputDialog):
    def __init__(self):
        super().__init__()

    def open_input_dialog(self):
        username, ok = self.getText(self, "Input username","Username:")
        if ok and username:
            return username

from PyQt6.QtWidgets import QInputDialog


class KParameterDialog(QInputDialog):
    def __init__(self):
        super().__init__()

    def open_input_dialog(self):
        k, ok = self.getText(self, "Input k parameter","k:")
        if ok and k:
            return int(k)

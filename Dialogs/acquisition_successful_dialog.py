from PyQt6.QtWidgets import QInputDialog, QDialogButtonBox, QDialog, QLabel, QVBoxLayout


class AcquisitionSuccessfulDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("SUCCESS!")
        QBtn = QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Close

        self.buttonBox = QDialogButtonBox(QBtn)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.close)

        layout = QVBoxLayout()
        message = QLabel("Data collected successfully!")
        layout.addWidget(message)
        layout.addWidget(self.buttonBox)
        self.setLayout(layout)
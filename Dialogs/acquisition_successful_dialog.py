from PyQt6.QtWidgets import QInputDialog, QDialogButtonBox, QDialog, QLabel, QVBoxLayout, QPushButton


class AcquisitionSuccessfulDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("SUCCESS!")
        btn_acq = QPushButton("See results")
        btn_acq.clicked.connect(self.app_window.show_acquisition_results)
        btn_acq = QPushButton("Return to home page")
        btn_acq.clicked.connect(parent.app_window.show_home_page)

        layout = QVBoxLayout()
        message = QLabel("Data collected successfully!")
        layout.addWidget(message)
        layout.addWidget(self.buttonBox)
        self.setLayout(layout)
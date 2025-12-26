from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton


class AcquisitionResultsPage(QWidget):
    def __init__(self, app_window, sample: dict):
        super().__init__()
        self.app_window = app_window
        self.sample = sample
        self.generate_layout()
        self.set_layout_values()
    def generate_layout(self):

        layout = QVBoxLayout()

        self.header = QLabel()
        self.header.setStyleSheet("font-weight: bold;")


        self.btn_home = QPushButton("Home Page")
        self.btn_home.clicked.connect(self.app_window.show_home)

        self.text = QTextEdit()
        self.text.setReadOnly(True)

        layout.addWidget(self.header)
        layout.addWidget(self.text)
        layout.addWidget(self.btn_home)
        self.setLayout(layout)

    def set_layout_values(self):
        self.header.setText(
            f"User: {self.sample['user_name']} | Sample ID: {self.sample['sample_id']}"
        )
        self.text.setText(self.format_sample())
    def format_sample(self) -> str:
        lines = []

        for measurement, values in self.sample["measurements"].items():
            lines.append(measurement.upper())
            for key, value in values.items():
                lines.append(f"  {key}: {value:.3f}")
            lines.append("")

        return "\n".join(lines)
    def set_features(self, features):
        self.sample = features
        self.set_layout_values()
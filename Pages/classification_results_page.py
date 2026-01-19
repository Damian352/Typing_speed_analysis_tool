from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton


class ClassificationnResultsPage(QWidget):
    def __init__(self, app_window, username):
        super().__init__()
        self.app_window = app_window
        self.username = username
        self.generate_layout()
        self.set_layout_values(username)
        
    def generate_layout(self):

        layout = QVBoxLayout()

        self.header = QLabel()
        self.header.setStyleSheet("font-weight: bold;")


        self.btn_home = QPushButton("Home Page")
        self.btn_home.clicked.connect(self.app_window.show_home)

        self.text = QTextEdit()
        self.text.setReadOnly(True)

        layout.addWidget(self.header)
        #layout.addWidget(self.text)
        layout.addWidget(self.btn_home)
        self.setLayout(layout)

    def set_layout_values(self, username):
        self.header.setText(
            f"User: {username}"
        )
        #self.text.setText(self.format_sample())

    def format_sample(self) -> str:
        lines = []

        for measurement, values in self.sample["measurements"].items():
            lines.append(measurement.upper())
            for key, value in values.items():
                lines.append(f"  {key}: {value:.3f}")
            lines.append("")

        return "\n".join(lines)
    def set_predicted_user(self, username):
        self.username = username
        self.set_layout_values(username)
    
    def set_feature_vector(self, vector):
        lines = ["FEATURE VECTOR:"]
        for i, value in enumerate(vector):
            lines.append(f"{i:02d}: {value:.4f}")
        self.text.setText("\n".join(lines))
        #return lines
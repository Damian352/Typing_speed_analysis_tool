from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton


class ClassificationnAccuracyTestPage(QWidget):
    def __init__(self, app_window, results):
        super().__init__()
        self.app_window = app_window
        self.results = results
        self.generate_layout()
        self.set_layout_values()

    def set_result(self, results):
        self.results = results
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
            f"Results"
        )
        self.text.setText(self.format_results())

    def format_results(self) -> str:
        lines = []

        for result in self.results:
            metric = result["metric"]
            accuracy = result["accuracy"]
            correct = result["correct"]
            total = result["total"]

            lines.append(f"METRIC: {metric.value if hasattr(metric, 'value') else metric}")
            lines.append(f"Accuracy: {accuracy:.2f}%")
            lines.append(f"Correct classifications: {correct} / {total}")
            lines.append("-" * 40)

        return "\n".join(lines)



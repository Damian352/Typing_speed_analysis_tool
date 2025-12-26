from PyQt6.QtWidgets import QStackedWidget, QWidget, QVBoxLayout

from Dialogs.acquisition_username_dialog import AcquisitionUsernameDialog
from Pages.acquisition_page import AcquisitionPage
from Pages.classification_page import ClassificationPage
from Pages.home_page import HomePage


class AppWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Typing Speed Analysis Tool")
        self.setFixedSize(400,300)
        self.stack = QStackedWidget()

        self.home_page = HomePage(self)
        self.acquisition_page = AcquisitionPage(self)
        self.classification_page = ClassificationPage(self)

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.acquisition_page)
        self.stack.addWidget(self.classification_page)

        layout = QVBoxLayout()
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def show_home(self):
        self.stack.setCurrentWidget(self.home_page)

    def show_acquisition(self):
        self.acquisition_page.username = AcquisitionUsernameDialog().open_input_dialog()
        self.stack.setCurrentWidget(self.acquisition_page)

    def show_classification(self):
        self.stack.setCurrentWidget(self.classification_page)
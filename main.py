import sys

from PyQt6.QtWidgets import QApplication

from Pages.app_window import AppWindow
from Pages.home_page import HomePage
from Utils.prototype_data_generator import PrototypeDataGenerator

if __name__ == "__main__":
#    PrototypeDataGenerator(50, 3,"Data/sample_data.json").generate_data()
    app = QApplication(sys.argv)
    window = AppWindow()
    window.show()
    app.exec()

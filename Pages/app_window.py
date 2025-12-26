from PyQt6.QtWidgets import QStackedWidget, QWidget, QVBoxLayout

from Acquisition.dwell_time_measurement import DwellTimeMeasurement
from Acquisition.flight_time_measurement import FlightTimeMeasurement
from Acquisition.result import Result
from DataProcessing.data_processor import DataProcessor
from Dialogs.acquisition_username_dialog import AcquisitionUsernameDialog
from Pages.acquisition_page import AcquisitionPage
from Pages.acquisition_results_page import AcquisitionResultsPage
from Pages.classification_page import ClassificationPage
from Pages.home_page import HomePage
from Utils.json_loader import JsonLoader


class AppWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Typing Speed Analysis Tool")
        self.setFixedSize(400, 300)
        self.stack = QStackedWidget()

        self.data_processor = DataProcessor([DwellTimeMeasurement(),FlightTimeMeasurement()])
        self.datafile_path = "Data/sample_data.json"
        self.home_page = HomePage(self)
        self.acquisition_page = None
        self.classification_page = None
        self.acquisition_results_page = None

        self.stack.addWidget(self.home_page)

        layout = QVBoxLayout()
        layout.addWidget(self.stack)
        self.setLayout(layout)

    def show_home(self):
        self.stack.setCurrentWidget(self.home_page)

    def show_acquisition(self):
        dialog = AcquisitionUsernameDialog()
        username = dialog.open_input_dialog()
        if not username:
            return
        if self.acquisition_page is None:
            self.acquisition_page = AcquisitionPage(self, username)
            self.acquisition_page.acquisition_finished.connect(
                self.on_acquisition_finished
            )
        else:
            self.acquisition_page.restart(username)

        self.stack.addWidget(self.acquisition_page)
        self.stack.setCurrentWidget(self.acquisition_page)

    def show_classification(self):
        if self.classification_page is None:
            self.classification_page = ClassificationPage(self)
            self.stack.addWidget(self.classification_page)
        self.stack.setCurrentWidget(self.classification_page)

    def show_acquisition_results(self, features):
        if self.acquisition_results_page is None:
            self.acquisition_results_page = AcquisitionResultsPage(self, features)
            self.stack.addWidget(self.acquisition_results_page)
        else:
            self.acquisition_results_page.set_features(features)
        self.stack.setCurrentWidget(self.acquisition_results_page)

    def on_acquisition_finished(self, result: Result):
        feature_vector = self.data_processor.process_raw_result(result)
        JsonLoader().save_feature_vectors_json(feature_vector,self.datafile_path)

        self.show_acquisition_results(feature_vector)
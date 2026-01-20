from PyQt6.QtWidgets import QStackedWidget, QWidget, QVBoxLayout

from Acquisition.dwell_time_measurement import DwellTimeMeasurement
from Acquisition.flight_time_measurement import FlightTimeMeasurement
from Acquisition.result import Result
from DataProcessing.data_processor import DataProcessor
from Dialogs.acquisition_username_dialog import AcquisitionUsernameDialog
from Dialogs.metric_selection_dialog import MetricSelectionDialog
from Dialogs.k_parameter_dialog import KParameterDialog
from Pages.acquisition_page import AcquisitionPage
from Pages.acquisition_results_page import AcquisitionResultsPage
from Pages.classification_page import ClassificationPage
from Pages.classification_results_page import ClassificationnResultsPage
from Pages.classification_accuracy_test_page import ClassificationnAccuracyTestPage
from Pages.home_page import HomePage
from Utils.json_loader import JsonLoader

import numpy as np

class AppWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Typing Speed Analysis Tool")
        self.setFixedSize(400, 300)
        self.stack = QStackedWidget()

        self.datafile_path = "Data/data.json"
        self.data_processor = DataProcessor([DwellTimeMeasurement(),FlightTimeMeasurement()], self.datafile_path)

        self.home_page = HomePage(self)
        self.acquisition_page = None
        self.classification_page = None
        self.acquisition_results_page = None
        self.classification_results_page = None
        self.classification_accuracy_page = None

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
        dialog = MetricSelectionDialog()
        metric = dialog.open_input_dialog()
        if not metric:
            return
        if self.classification_page is None:
            self.classification_page = ClassificationPage(self, metric)
            self.classification_page.classification_finished.connect(
                self.on_classification_finished
            )
        else:
            self.classification_page.restart(metric)
        
        self.stack.addWidget(self.classification_page)
        self.stack.setCurrentWidget(self.classification_page)
    
    def show_accuracy_result(self):
        dialog = KParameterDialog()
        k = dialog.open_input_dialog()
        if not k:
            return
        if self.classification_accuracy_page is None:
            results = self.data_processor.classification_accuracy_test(k)
            self.classification_accuracy_page = ClassificationnAccuracyTestPage(self, results)
        else:
            results = self.data_processor.classification_accuracy_test(k)
            self.classification_accuracy_page.set_result(results)
        self.stack.addWidget(self.classification_accuracy_page)
        self.stack.setCurrentWidget(self.classification_accuracy_page)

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

    def show_classification_results(self, username):
        if self.classification_results_page is None:
            self.classification_results_page = ClassificationnResultsPage(self, username)
            self.stack.addWidget(self.classification_results_page)
        else:
            self.classification_results_page.set_predicted_user(username)
        self.stack.setCurrentWidget(self.classification_results_page)


    def on_classification_finished(self, result: Result):
        feature_vector = self.data_processor.process_raw_result(result, True)

        wynik = self.data_processor.classify(feature_vector, self.classification_page.metric)

        self.show_classification_results(wynik)
    
    

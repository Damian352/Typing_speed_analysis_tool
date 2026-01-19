import json
import numpy as np
from typing import Dict, Any

from Acquisition.dwell_time_measurement import DwellTimeMeasurement
from Acquisition.flight_time_measurement import FlightTimeMeasurement
from Acquisition.imeasurement import IMeasurement
from Acquisition.result import Result
from Classification.result import Result
from Utils.json_loader import JsonLoader
from Classification.euclidean_metric import EuclideanMetric
from Classification.bray_curtis_metric import BrayCurtisMetric
from Classification.chebyshev_metric import ChebyshevMetric
from Classification.mahalanobis_metric import MahalanobisMetric
from Classification.manhattan_metric import ManhattanMetric
from Classification.feature_utils import build_feature_template, compute_feature_stats
from Classification.knn_method import KNNClassifier
from Utils.enums import Metric

class DataProcessor:
    def __init__(self, measurements: list[IMeasurement], datafile_path="Data/sample_data.json"):
        self.measurements = measurements
        self.datafile_path = datafile_path


    def process_raw_result(self, result: Result, isClassification=False) -> dict[str, any]:
        """ Process the Result class containing raw key press information. """
        feature_vector = {}
        for measurement in self.measurements:
            if measurement.is_applicable(result):
                features = measurement.compute(result)
                feature_vector[measurement.name().value] = features
        if isClassification is False:
            user_id, sample_id = self.identify_user(result.user_name)
            return {
                "user_id": user_id,
                "user_name": result.user_name,
                "sample_id": sample_id,
                "measurements": feature_vector
            }
        return {
            "measurements": feature_vector
        }

    def identify_user(self, user_name):
        with open(self.datafile_path, 'r') as file:
            data = json.load(file)
        users_samples = [s for s in data if s["user_name"] == user_name]

        if not users_samples:
            user_id = max((s["user_id"] for s in data), default=0) + 1
            sample_id = 1
        else:
            user_id = users_samples[0]["user_id"]
            sample_id = len(users_samples) + 1
        return user_id, sample_id
    def prepare_dataset(self, results: list[Result]) -> list[dict[str, any]]:
        """
        Converts a Result list to list:
        {
            'features': Dict[str, float],
            'label': user_id
        }
        """
        pass

    def extract_feature_vector(self, sample) -> np.ndarray:
        """
        Zamienia wynik process_raw_result na uporządkowany wektor cech.
        Kolejność:
        1. po nazwach pomiarów (Measurement enum / klucze dict)
        2. po nazwach cech wewnątrz pomiaru
        """
        measurements = sample["measurements"]

        vector = []

        for measurement_name in sorted(measurements.keys()):
            traits = measurements[measurement_name]

            for trait_name in sorted(traits.keys()):
                vector.append(traits[trait_name])

        return np.array(vector, dtype=float)

    def classify(self, sample, metric):
        data = []
        predicted_user = ""
        with open(self.datafile_path, 'r') as file:
            data = json.load(file)
        

        if metric == Metric.EUCLIDEAN_METRIC:
            metric_method = EuclideanMetric()
            knn = KNNClassifier(3, metric = metric_method)
            predicted_user = knn.classify_sample(sample, data)
            

        if metric == Metric.BRAY_CURTIS_METRIC:
            metric_method = BrayCurtisMetric()
            knn = KNNClassifier(3, metric = metric_method)
            predicted_user = knn.classify_sample(sample, data)
        
        if metric == Metric.CHEBYSHEV_METRIC:
            metric_method = ChebyshevMetric()
            knn = KNNClassifier(3, metric = metric_method)
            predicted_user = knn.classify_sample(sample, data)
        
        if metric == Metric.MAHALANOBIS_METRIC:
            cov = MahalanobisMetric.compute_covariance_inverse(data)
            metric_method = MahalanobisMetric(cov)
            knn = KNNClassifier(3, metric = metric_method)
            predicted_user = knn.classify_sample(sample, data)
        
        if metric == Metric.MANHATTAN_METRIC:
            metric_method = ManhattanMetric()
            knn = KNNClassifier(3, metric = metric_method)
            predicted_user = knn.classify_sample(sample, data)
        
        return predicted_user
    
    def classification_accuracy_test(self, k):
        with open(self.datafile_path, 'r') as file:
            data = json.load(file)

        template = build_feature_template(data)
        stats = compute_feature_stats(data, template)

        # macierz do Mahalanobisa
        matrix = np.array([
            [(s["measurements"].get(m, {}).get(t, 0.0) - stats[(m, t)][0]) / stats[(m, t)][1]
            for (m, t) in template]
            for s in data
        ])

        cov_inv = MahalanobisMetric.compute_covariance_inverse(matrix)

        classifiers = [
            KNNClassifier(k, EuclideanMetric(template, stats)),
            KNNClassifier(k, ManhattanMetric(template, stats)),
            KNNClassifier(k, ChebyshevMetric(template, stats)),
            KNNClassifier(k, BrayCurtisMetric(template, stats)),
            KNNClassifier(k, MahalanobisMetric(template, stats, cov_inv)),
        ]

        results = []
        for clf in classifiers:
            results.append(clf.leave_one_out(data))

        return results




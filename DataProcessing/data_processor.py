import json
import numpy as np
from typing import Dict, Any

from Acquisition.dwell_time_measurement import DwellTimeMeasurement
from Acquisition.flight_time_measurement import FlightTimeMeasurement
from Acquisition.imeasurement import IMeasurement
from Acquisition.result import Result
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
    def __init__(self, measurements: list[IMeasurement], datafile_path="Data/data.json"):
        self.measurements = measurements
        self.datafile_path = datafile_path
        self.template = None
        self.stats = None
        self.data = None
        self.k = 3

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

    def prepare_classification_data(self):
        with open(self.datafile_path, 'r') as file:
            self.data = json.load(file)

        self.template = build_feature_template(self.data)
        self.stats = compute_feature_stats(self.data, self.template)

    def classify(self, sample, metric):
        if self.template or self.stats is None:
            self.prepare_classification_data()
        predicted_user = ""

        matrix = self.calculate_mahalanobis_matrix()
        cov_inv = MahalanobisMetric.compute_covariance_inverse(matrix)

        if metric == Metric.EUCLIDEAN_METRIC:
            metric_method = EuclideanMetric(self.template, self.stats)
        elif metric == Metric.BRAY_CURTIS_METRIC:
            metric_method = BrayCurtisMetric(self.template, self.stats)
        elif metric == Metric.CHEBYSHEV_METRIC:
            metric_method = ChebyshevMetric(self.template, self.stats)
        elif metric == Metric.MAHALANOBIS_METRIC:
            metric_method = MahalanobisMetric(self.template, self.stats,cov_inv)
        elif metric == Metric.MANHATTAN_METRIC:
            metric_method = ManhattanMetric(self.template, self.stats)
        else:
            metric_method = EuclideanMetric(self.template, self.stats)

        knn = KNNClassifier(self.k, metric=metric_method)
        predicted_user = knn.classify_sample(sample, self.data)
        
        return predicted_user

    def calculate_mahalanobis_matrix(self):
        matrix = np.array([
            [(s["measurements"].get(m, {}).get(t, 0.0) - self.stats[(m, t)][0]) / self.stats[(m, t)][1]
            for (m, t) in self.template]
            for s in self.data
        ])
        return matrix
    def classification_accuracy_test(self, k):
        if self.template or self.stats is None:
            self.prepare_classification_data()

        # macierz do Mahalanobisa

        matrix = self.calculate_mahalanobis_matrix()
        cov_inv = MahalanobisMetric.compute_covariance_inverse(matrix)

        classifiers = [
            KNNClassifier(k, EuclideanMetric(self.template, self.stats), threshold=10.0),
            KNNClassifier(k, ManhattanMetric(self.template, self.stats), threshold=30.0),
            KNNClassifier(k, ChebyshevMetric(self.template, self.stats), threshold=15.0),
            KNNClassifier(k, BrayCurtisMetric(self.template, self.stats), threshold=10.0),
            KNNClassifier(k, MahalanobisMetric(self.template, self.stats, cov_inv), threshold=20.0),
        ]

        results = []
        for clf in classifiers:
            results.append(clf.leave_one_out(self.data))

        return results




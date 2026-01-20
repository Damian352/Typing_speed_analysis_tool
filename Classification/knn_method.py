import numpy as np
from typing import Dict, Any, List
from collections import defaultdict, Counter

from Classification.euclidean_metric import EuclideanMetric
from Classification.bray_curtis_metric import BrayCurtisMetric
from Classification.chebyshev_metric import ChebyshevMetric
from Classification.mahalanobis_metric import MahalanobisMetric
from Classification.manhattan_metric import ManhattanMetric
from Utils.enums import Metric
from Classification.imetric import IMetric

class KNNClassifier:
    """
    Klasyfikator k-NN do klasyfikacji.
    """

    def __init__(self, k: int, metric: IMetric, threshold: float | None = None):
        self.k = k
        self.metric = metric
        self.threshold = threshold

    def classify_sample(self, test_sample: dict, database: list[dict]) -> str:
        """
        Zwraca user_name najbardziej pasującego użytkownika.
        """

        distances = []

        for train_sample in database:
            dist = self.metric.distance(test_sample, train_sample)
            label = train_sample["user_name"]
            distances.append((dist, label))

        distances.sort(key=lambda x: x[0])

        # Użytkownik nie wpisany do bazy
        if self.threshold is not None:
            min_dist = distances[0][0]
            if min_dist > self.threshold:
                return None

        k_nearest = distances[:self.k]

        return self._vote(k_nearest)

    def leave_one_out(self, database: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Wykonuje klasyfikację leave-one-out
        dla całej bazy danych.
        """

        correct = 0
        total = len(database)
        results = []

        for i, test_sample in enumerate(database):
            train_set = database[:i] + database[i + 1:]

            predicted = self.classify_sample(test_sample, train_set)
            actual = test_sample["user_name"]

            is_correct = predicted == actual
            if is_correct:
                correct += 1

            results.append({
                "sample_id": test_sample["sample_id"],
                "actual": actual,
                "predicted": predicted,
                "correct": is_correct
            })

        accuracy = correct / total * 100.0

        return {
            "metric": self.metric.name(),
            "accuracy": accuracy,
            "correct": correct,
            "total": total
           # "details": results
        }


    def _vote(self, neighbors: list[tuple[float, str]]) -> str:
        from collections import Counter, defaultdict

        counts = Counter(label for _, label in neighbors)
        max_count = max(counts.values())

        candidates = [
            cls for cls, cnt in counts.items()
            if cnt == max_count
        ]

        if len(candidates) == 1:
            return candidates[0]

        sums = defaultdict(float)
        for dist, label in neighbors:
            if label in candidates:
                sums[label] += dist

        return min(sums, key=sums.get)

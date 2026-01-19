import numpy as np
from typing import Dict, Any

from Classification.imetric import IMetric
from Utils.enums import Metric


class MahalanobisMetric(IMetric):

    def __init__(self, template, stats, cov_inv):
        self.template = template
        self.stats = stats
        self.cov_inv = cov_inv

    def name(self) -> Metric:
        return Metric.MAHALANOBIS_METRIC.value

    def distance(self, a: Dict[str, Any], b: Dict[str, Any]) -> float:
        va = self._extract(a)
        vb = self._extract(b)
        diff = va - vb
        return float(np.sqrt(diff.T @ self.cov_inv @ diff))

    def _extract(self, sample: Dict[str, Any]) -> np.ndarray:
        vec = []
        meas = sample["measurements"]

        for f in self.template:
            m, t = f
            val = meas.get(m, {}).get(t, 0.0)
            mean, std = self.stats[f]
            vec.append((val - mean) / std)

        return np.array(vec, dtype=float)

    @staticmethod
    def compute_covariance_inverse(matrix: np.ndarray) -> np.ndarray:
        cov = np.cov(matrix, rowvar=False)
        cov += np.eye(cov.shape[0]) * 1e-6
        return np.linalg.inv(cov)

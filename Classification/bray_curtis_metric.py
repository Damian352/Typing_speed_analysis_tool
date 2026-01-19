import numpy as np
from typing import Dict, Any

from Classification.imetric import IMetric
from Utils.enums import Metric


class BrayCurtisMetric(IMetric):

    def __init__(self, template, stats):
        self.template = template
        self.stats = stats

    def name(self) -> Metric:
        return Metric.BRAY_CURTIS_METRIC.value

    def distance(self, a: Dict[str, Any], b: Dict[str, Any]) -> float:
        va = self._extract(a)
        vb = self._extract(b)

        numerator = np.sum(np.abs(va - vb))
        denominator = np.sum(np.abs(va + vb))

        return float(numerator / denominator) if denominator != 0 else 0.0

    def _extract(self, sample: Dict[str, Any]) -> np.ndarray:
        vec = []
        meas = sample["measurements"]

        for f in self.template:
            m, t = f
            val = meas.get(m, {}).get(t, 0.0)
            mean, std = self.stats[f]
            vec.append((val - mean) / std)

        return np.array(vec, dtype=float)

from abc import ABC, abstractmethod
from typing import Dict

from Utils.enums import Metric


class IMetric(ABC):

    @abstractmethod
    def name(self) -> Metric:
        """ Metric name (ex. Metric.euclidean) """
        pass

    @abstractmethod
    def distance(
        self,
        vector_a: Dict[str, float],
        vector_b: Dict[str, float]
    ) -> float:
        """ Calculates the distance between two feature vectors. """
        pass

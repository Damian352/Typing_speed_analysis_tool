from abc import ABC, abstractmethod

from Classification.imetric import IMetric
from Utils.enums import Method


class IMethod(ABC):
    @abstractmethod
    def name(self) -> Method:
        """ Method name (ex. Method.KNN) """
        pass
    @abstractmethod
    def classify(
        self,
        test_vector: dict[str, float],
        train_vectors: list[dict[str, any]],
        metric: IMetric
    ) -> any:
        """ Classifies one vector based on other training vectors. """
        pass
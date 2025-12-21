from abc import ABC, abstractmethod
from typing import Dict

from Acquisition.result import Result
from Utils.enums import Measurement

class IMeasurement(ABC):

    @abstractmethod
    def name(self) -> Measurement:
        """ Measurement type, ex. (Measurement.DWELL_TIME) """
        pass

    @abstractmethod
    def compute(self, result: Result) -> Dict[str, float]:
        """ Calculates values based on the raw Result class data.
        Returns dictionary with each trait and its value."""
        pass

    def is_applicable(self, result: Result) -> bool:
        """ Is it possible to calculate this measurement for this sample?
        (Some measurements require differences between two keys.) """
        return True

    def allows_negative_values(self) -> bool:
        """ Does the measurement allow negative values? (ex. flight time). """
        return False

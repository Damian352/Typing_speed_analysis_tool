import statistics
from abc import ABC, abstractmethod
from typing import Dict

import Utils.arrays
from Acquisition.result import Result
from Utils.enums import Measurement, EventType
from Utils.json_loader import JsonLoader
from Utils.arrays import ALPHABET_DWELL_TIME


class DwellTimeMeasurement():

    def name(self) -> Measurement:
        return Measurement.DWELL_TIME

    def compute(self, result: Result) -> Dict[str, float]:
        """ Calculates values based on the raw Result class data.
        Returns dictionary with each trait and its value."""
        MS_TO_SECONDS = 1 / 1000

        dwell_times = {}
        active_keys = {}
        feature_vector = {}
        for letter in ALPHABET_DWELL_TIME:
            dwell_times[letter] = []
        for event in result.events:
            if not event.key.isalpha():
                continue
            key = event.key.lower()
            if event.event_type == EventType.PRESS:
                active_keys[key] = event.timestamp
            if event.event_type == EventType.RELEASE and key in active_keys:
                dwell_ms = event.timestamp - active_keys.pop(key)
                dwell_times[key].append(dwell_ms)
        for letter, times in dwell_times.items():
            feature_vector[letter] = (
                round(statistics.mean(times) * MS_TO_SECONDS, 3)
                if times else 0.0
            )
        return feature_vector
    def is_applicable(self, result: Result) -> bool:
        """ Is it possible to calculate this measurement for this sample? """
        all_letters = [0]*26
        for event in result.events:
            if event.key.isalpha():
                all_letters[ord(event.key.lower())-97] = 1
        return sum(all_letters) == 26

    def allows_negative_values(self) -> bool:
        """ Does the measurement allow negative values?"""
        return False

result = JsonLoader().load_result_json("../Data/result.json")
dtm = DwellTimeMeasurement()
print(dtm.compute(result))
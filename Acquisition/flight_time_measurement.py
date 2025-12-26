import statistics
from abc import ABC, abstractmethod
from typing import Dict

import Utils.arrays
from Acquisition.result import Result
from Utils.enums import Measurement, EventType
from Utils.json_loader import JsonLoader
from Utils.arrays import ALPHABET_FLIGHT_TIME, BASE_ALPHABET


class FlightTimeMeasurement():

    def name(self) -> Measurement:
        return Measurement.DWELL_TIME

    def compute(self, result: Result) -> Dict[str, float]:
        """ Calculates values based on the raw Result class data.
        Returns dictionary with each trait and its value."""
        MS_TO_SECONDS = 1 / 1000
        ALPHABET_CONVERSION = {}
        for i in range(len(ALPHABET_FLIGHT_TIME)):
            ALPHABET_CONVERSION[BASE_ALPHABET[i]] = ALPHABET_FLIGHT_TIME[i]
        flight_times = {}
        active_key = ""
        active_key_timestamp = 0
        feature_vector = {}
        for letter in ALPHABET_FLIGHT_TIME:
            flight_times[letter] = []
        for event in result.events:
            if event.event_type != EventType.PRESS:
                continue
            if active_key != "" and active_key.isalpha():
                flight_ms = event.timestamp - active_key_timestamp
                key = ALPHABET_CONVERSION[active_key.lower()]
                flight_times[key].append(flight_ms)
            active_key = event.key
            active_key_timestamp = event.timestamp
        for letter, times in flight_times.items():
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
dtm = FlightTimeMeasurement()
print(dtm.compute(result))
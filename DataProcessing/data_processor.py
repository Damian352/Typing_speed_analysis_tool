import json

from Acquisition.dwell_time_measurement import DwellTimeMeasurement
from Acquisition.flight_time_measurement import FlightTimeMeasurement
from Acquisition.imeasurement import IMeasurement
from Acquisition.result import Result
from Utils.json_loader import JsonLoader


class DataProcessor:
    def __init__(self, measurements: list[IMeasurement], datafile_path="Data/sample_data.json"):
        self.measurements = measurements
        self.datafile_path = datafile_path


    def process_raw_result(self, result: Result) -> dict[str, any]:
        """ Process the Result class containing raw key press information. """
        feature_vector = {}
        for measurement in self.measurements:
            if measurement.is_applicable(result):
                features = measurement.compute(result)
                feature_vector[measurement.name().value] = features
        user_id, sample_id = self.identify_user(result.user_name)
        return {
            "user_id": user_id,
            "user_name": result.user_name,
            "sample_id": sample_id,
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

from Acquisition.imeasurement import IMeasurement
from Acquisition.result import Result
from Utils.json_loader import JsonLoader


class DataProcessor:
    def __init__(self, measurements: list[IMeasurement]):
        self.measurements = measurements

    def process_raw_result(self, result: Result) -> dict[str, any]:
        """ Process the Result class containing raw key press information. """
        feature_vector = {}
        for measurement in self.measurements:
            if measurement.is_applicable(result):
                features = measurement.compute(result)

                for feature_name, value in features.items():
                    key = f"{measurement.name()}::{feature_name}"
                    feature_vector[key] = value
        return {
            "user_id": result.user_id,
            "user_name": result.user_name,
            "sample_id": result.sample_id,
            "features": feature_vector
        }

    def prepare_dataset(self, results: list[Result]) -> list[dict[str, any]]:
        """
        Converts a Result list to list:
        {
            'features': Dict[str, float],
            'label': user_id
        }
        """
        pass

result = JsonLoader().load_result_json("../Data/result.json")
print(result)
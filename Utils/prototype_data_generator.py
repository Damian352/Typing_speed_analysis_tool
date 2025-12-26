from Acquisition.result import KeyEvent, Result
from Utils.enums import Measurement, EventType
from Utils.arrays import ALPHABET_DWELL_TIME, ALPHABET_FLIGHT_TIME
import random
import json
from pathlib import Path

class PrototypeDataGenerator:
    def __init__(self, users_amount: int = 50, samples_amount: int = 3, path: str = None, measurements: list[Measurement] | Measurement = None):
        if measurements is None:
            measurements = [Measurement.DWELL_TIME, Measurement.FLIGHT_TIME]
        elif isinstance(measurements, Measurement):
            measurements = [measurements]
        else:
            measurements = list(measurements)
        self.users_amount = users_amount
        self.samples_amount = 3
        self.path = path
        self.measurements = measurements

    def generate_dwell_time_sample(self):
        base = random.uniform(0.08, 0.14)
        sample_dwell = {}
        for letter in ALPHABET_DWELL_TIME:
            val = base + random.uniform(-0.025, 0.025)
            sample_dwell[letter] = round(val, 3)
        return sample_dwell
    def generate_flight_time_sample(self):
        base = random.uniform(0.03, 0.08)
        sample_flight = {}
        for letter in ALPHABET_FLIGHT_TIME:
            val = base + random.uniform(-0.025, 0.025)
            sample_flight[letter] = round(val, 3)
        return sample_flight

    def generate_latency_sample(self):
        raise NotImplementedError("Latency measurement not implemented yet.")

    def generate_up_to_up_sample(self):
        raise NotImplementedError("Up to up measurement not implemented yet.")

    def generate_sample_result(self, user_name: str = "test", num_keys: int = 200) -> Result:
        events = []
        current_time = 1_000_000

        for _ in range(num_keys):
            key = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ,")
            events.append(KeyEvent(key=key, event_type=EventType.PRESS, timestamp=current_time))
            current_time += random.randint(50, 250)
            events.append(KeyEvent(key=key, event_type=EventType.RELEASE, timestamp=current_time))
            current_time += random.randint(30, 200)

        return Result(user_name=user_name, events=events)

    def generate_data(self):
        data = []
        for i in range(self.users_amount):
            user_id = i + 1
            user_name = f"user_{user_id}"
            for sample_id in range(self.samples_amount):
                s_id = sample_id + 1
                sample = {
                    "user_id": user_id,
                    "user_name": user_name,
                    "sample_id": s_id,
                    "measurements": {}
                }
                if Measurement.DWELL_TIME in self.measurements:
                    sample["measurements"]["dwell_time"] = (
                        self.generate_dwell_time_sample()
                    )
                if Measurement.FLIGHT_TIME in self.measurements:
                    sample["measurements"]["flight_time"] = (
                        self.generate_flight_time_sample()
                    )
                if Measurement.LATENCY_MEASUREMENT in self.measurements:
                    sample["measurements"]["latency"] = (
                        self.generate_latency_sample()
                    )
                if Measurement.UP_TO_UP_MEASUREMENT in self.measurements:
                    sample["measurements"]["up_to_up"] = (
                        self.generate_up_to_up_sample()
                    )
                data.append(sample)

        if self.path is not None:
            with open(self.path, "w") as f:
                json.dump(data, f, indent=2)
        return data

import json
from dataclasses import asdict

from Acquisition.result import Result, KeyEvent
from Utils.enums import EventType


class JsonLoader:

    def save_result_json(self, result: Result, path: str):
        dict_result = asdict(result)
        for event in dict_result['events']:
            event['event_type'] = event['event_type'].value
        with open(path, 'w') as f:
            json.dump(dict_result, f, indent=2)

    def load_result_json(self, path: str) -> Result:
        with open(path, 'r') as f:
            data = json.load(f)
        events = [KeyEvent(
            key=e['key'],
            event_type=EventType(e['event_type']),
            timestamp=e['timestamp']
        ) for e in data['events']]
        return Result(
            user_name=data['user_name'],
            events=events,
            user_id=data.get('user_id'),
            sample_id=data.get('sample_id')
        )
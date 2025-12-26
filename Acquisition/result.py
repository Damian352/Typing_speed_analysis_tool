from dataclasses import dataclass
from Utils.enums import EventType

@dataclass(frozen=True)
class KeyEvent:
    key: str
    event_type: EventType
    timestamp: int
    # def __str__(self):
    #     return f"{self.key} {self.event_type} {self.timestamp}"



@dataclass(frozen=True)
class Result:
    user_name: str
    events: list[KeyEvent]
    user_id: int = None
    sample_id: int = None

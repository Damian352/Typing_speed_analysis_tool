from dataclasses import dataclass
from Utils.enums import EventType

@dataclass(frozen=True)
class KeyEvent:
    key: str
    event_type: EventType
    timestamp: int

@dataclass(frozen=True)
class Result:
    events: list[KeyEvent]
    user_id: int = None
    sample_id: int = None

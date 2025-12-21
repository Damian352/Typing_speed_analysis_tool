from dataclasses import dataclass


@dataclass(frozen=True)
class KeyEvent:
    key: str
    event_type: str
    timestamp: float


@dataclass(frozen=True)
class Result:
    user_name: str
    user_id: int
    sample_id: int
    events: list[KeyEvent]

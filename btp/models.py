from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Event:
    time: datetime
    source: str
    ip: str
    user: str
    action: str      


@dataclass(frozen=True)
class Alert:
    rule: str
    ip: str
    severity: str
    count: int

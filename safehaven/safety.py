"""Safety check-in utilities."""

from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Sequence


@dataclass
class UserProfile:
    id: str
    name: str
    home_lat: float
    home_lon: float
    status: str
    contacts: Sequence[str]
    languages: Sequence[str]

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "home_lat": self.home_lat,
            "home_lon": self.home_lon,
            "status": self.status,
            "contacts": list(self.contacts),
            "languages": list(self.languages),
        }


@dataclass
class SafetyEvent:
    user_id: str
    status: str
    note: str
    timestamp: str
    notified_contacts: Sequence[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "user_id": self.user_id,
            "status": self.status,
            "note": self.note,
            "timestamp": self.timestamp,
            "notified_contacts": list(self.notified_contacts),
        }


class SafetyService:
    """Stores user profiles in-memory and emits safety events."""

    def __init__(self, users_path: pathlib.Path):
        with users_path.open("r", encoding="utf-8") as fh:
            payload = json.load(fh)
        self.users: Dict[str, UserProfile] = {record["id"]: UserProfile(**record) for record in payload}
        self.events: List[SafetyEvent] = []

    def set_status(self, user_id: str, status: str, note: str | None = None) -> SafetyEvent:
        profile = self.users[user_id]
        profile.status = status
        event = SafetyEvent(
            user_id=user_id,
            status=status,
            note=note or "",
            timestamp=datetime.now(tz=timezone.utc).isoformat(),
            notified_contacts=profile.contacts,
        )
        self.events.append(event)
        return event

    def get_user(self, user_id: str) -> dict:
        return self.users[user_id].to_dict()

    def list_events(self, limit: int = 20) -> List[dict]:
        return [event.to_dict() for event in self.events[-limit:]]

"""Utilities for simulating crisis data ingestion and classification."""

from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass
from typing import Iterable, List, Sequence


@dataclass
class CrisisEvent:
    """Structured representation of a crisis event."""

    id: str
    type: str
    severity: int
    headline: str
    description: str
    lat: float
    lon: float
    updated_at: str
    sources: Sequence[str]
    advice: Sequence[str]

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": self.type,
            "severity": self.severity,
            "headline": self.headline,
            "description": self.description,
            "lat": self.lat,
            "lon": self.lon,
            "updated_at": self.updated_at,
            "sources": list(self.sources),
            "advice": list(self.advice),
        }


class CrisisAggregator:
    """Loads and filters crisis events from JSON feeds."""

    def __init__(self, feed_paths: Iterable[pathlib.Path]):
        self.feed_paths = list(feed_paths)

    def load(self) -> List[CrisisEvent]:
        events: List[CrisisEvent] = []
        for feed in self.feed_paths:
            with feed.open("r", encoding="utf-8") as fh:
                payload = json.load(fh)
            for record in payload:
                events.append(CrisisEvent(**record))
        events.sort(key=lambda e: (e.severity, e.updated_at), reverse=True)
        return events

    def filter_by_type(self, events: Sequence[CrisisEvent], *, crisis_type: str) -> List[CrisisEvent]:
        return [event for event in events if event.type == crisis_type]

    def filter_by_min_severity(
        self, events: Sequence[CrisisEvent], *, severity: int
    ) -> List[CrisisEvent]:
        return [event for event in events if event.severity >= severity]

    def summarize(self, events: Sequence[CrisisEvent]) -> List[dict]:
        return [event.to_dict() for event in events]

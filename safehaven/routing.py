"""Routing utilities for matching resources to users."""

from __future__ import annotations

import json
import math
import pathlib
from dataclasses import dataclass
from typing import List, Sequence


@dataclass
class Resource:
    id: str
    name: str
    type: str
    lat: float
    lon: float
    capacity: int
    occupancy: int
    status: str
    contact: str
    routes: Sequence[str]

    def to_dict(self) -> dict:
        available = max(self.capacity - self.occupancy, 0)
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "lat": self.lat,
            "lon": self.lon,
            "capacity": self.capacity,
            "occupancy": self.occupancy,
            "available": available,
            "status": self.status,
            "contact": self.contact,
            "routes": list(self.routes),
        }


class ResourceRouter:
    """Performs low-latency nearest-neighbor queries in memory."""

    def __init__(self, resource_path: pathlib.Path):
        with resource_path.open("r", encoding="utf-8") as fh:
            payload = json.load(fh)
        self.resources = [Resource(**record) for record in payload]

    def find_nearest(self, lat: float, lon: float, *, resource_type: str, limit: int = 1) -> List[dict]:
        matches = [res for res in self.resources if res.type == resource_type]
        matches.sort(key=lambda res: self._distance_km(lat, lon, res.lat, res.lon))
        return [res.to_dict() for res in matches[:limit]]

    @staticmethod
    def _distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        # Haversine distance
        rad = math.pi / 180
        dlat = (lat2 - lat1) * rad
        dlon = (lon2 - lon1) * rad
        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(lat1 * rad) * math.cos(lat2 * rad) * math.sin(dlon / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return 6371 * c

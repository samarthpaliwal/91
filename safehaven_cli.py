"""Command-line interface for SafeHaven AI prototype."""

from __future__ import annotations

import argparse
import json
import pathlib
from typing import Any, Dict

from safehaven import CrisisAggregator, ResourceRouter, SafetyService

BASE_DIR = pathlib.Path(__file__).parent
DATA_DIR = BASE_DIR / "data"


def _load_aggregator() -> CrisisAggregator:
    feed = DATA_DIR / "crisis_events.json"
    return CrisisAggregator([feed])


def _load_router() -> ResourceRouter:
    return ResourceRouter(DATA_DIR / "resources.json")


def _load_safety() -> SafetyService:
    return SafetyService(DATA_DIR / "users.json")


def handle_crises(args: argparse.Namespace) -> Dict[str, Any]:
    aggregator = _load_aggregator()
    events = aggregator.load()
    if args.type:
        events = aggregator.filter_by_type(events, crisis_type=args.type)
    if args.min_severity:
        events = aggregator.filter_by_min_severity(events, severity=args.min_severity)
    events = events[: args.limit]
    return {"crises": aggregator.summarize(events)}


def handle_route(args: argparse.Namespace) -> Dict[str, Any]:
    router = _load_router()
    results = router.find_nearest(args.lat, args.lon, resource_type=args.resource, limit=args.limit)
    return {"query": {"lat": args.lat, "lon": args.lon, "resource": args.resource}, "results": results}


def handle_check_in(args: argparse.Namespace) -> Dict[str, Any]:
    service = _load_safety()
    event = service.set_status(args.user, args.status, note=args.note)
    return {"event": event.to_dict()}


def main() -> None:
    parser = argparse.ArgumentParser(description="SafeHaven AI crisis coordinator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    crises_parser = subparsers.add_parser("crises", help="List crisis events")
    crises_parser.add_argument("--type", choices=["flood", "fire", "hurricane"], help="Filter by type")
    crises_parser.add_argument("--min-severity", type=int, default=0, help="Minimum severity (1-5)")
    crises_parser.add_argument("--limit", type=int, default=10, help="Number of events to return")
    crises_parser.set_defaults(func=handle_crises)

    route_parser = subparsers.add_parser("route", help="Locate nearest resource")
    route_parser.add_argument("--lat", type=float, required=True)
    route_parser.add_argument("--lon", type=float, required=True)
    route_parser.add_argument("--resource", choices=["shelter", "medical", "distribution"], required=True)
    route_parser.add_argument("--limit", type=int, default=1)
    route_parser.set_defaults(func=handle_route)

    check_in_parser = subparsers.add_parser("check-in", help="Mark a user safe")
    check_in_parser.add_argument("--user", required=True)
    check_in_parser.add_argument("--status", required=True)
    check_in_parser.add_argument("--note")
    check_in_parser.set_defaults(func=handle_check_in)

    args = parser.parse_args()
    payload = args.func(args)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

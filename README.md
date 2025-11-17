# SafeHaven AI – Crisis Response Coordinator

SafeHaven AI is a command-line prototype of the **Crisis Response Coordinator** idea described in the hackathon brief. The tool demonstrates how a crisis response platform can ingest crisis signals, route emergency queries with extremely low latency, surface nearby resources, and track the safety status of loved ones.

## Features

* **Real-Time Crisis Aggregation** – Loads multiple simulated data feeds and classifies each incident by type, severity, and affected geographies.
* **Ultra-Low Latency Routing** – Uses an in-memory spatial index to identify the closest shelter, medical facility, or supply hub to a user's coordinates.
* **Resource Locator** – Provides structured metadata for each resource (capacity, contact, open status) and optional safe route hints.
* **Personal Safety Check-ins** – Users can mark themselves safe, request well-being checks for others, and emit family/friend notifications recorded in SmartMemory-inspired storage.
* **Voice Interface Hooks** – Demonstrates how ElevenLabs could provide a calm, multilingual voice interface via a simple API wrapper.

The prototype is intentionally lightweight to run inside the provided execution environment while showcasing the architectural pillars of the hackathon concept (Raindrop Smart Components, Cerebras, Vultr, ElevenLabs, Mapbox).

## Repository Structure

```
.
├── data/
│   ├── crisis_events.json         # Simulated feed of breaking emergencies
│   ├── resources.json             # Shelters, clinics, distribution hubs
│   └── users.json                 # Household graph for safety alerts
├── safehaven/
│   ├── __init__.py
│   ├── aggregator.py             # Crisis ingestion, dedupe, classification
│   ├── routing.py                # Low-latency spatial search utilities
│   ├── safety.py                 # Check-in manager & notification log
│   └── voice.py                  # ElevenLabs integration helper
├── safehaven_cli.py              # Command-line entry point
└── README.md
```

## Usage

1. **Install dependencies (only uses the Python standard library).**
2. **List all crises:**
   ```bash
   python safehaven_cli.py crises --limit 5
   ```
3. **Find the nearest shelter to a coordinate:**
   ```bash
   python safehaven_cli.py route --lat 29.76 --lon -95.37 --resource shelter
   ```
4. **Check in a user as safe and alert their contacts:**
   ```bash
   python safehaven_cli.py check-in --user alonzo --status safe --note "Reached community center"
   ```

Each command prints JSON-formatted results that could be consumed by a web or voice frontend. The CLI doubles as executable documentation for future integrations with Raindrop Smart Components, Vultr infrastructure, Cerebras inference, and ElevenLabs voices.

## Extending the Prototype

* Connect the aggregator to live feeds (weather, NOAA, GDACS, X/Twitter) using Vultr workers.
* Replace the JSON backing stores with Vultr Managed Databases + SmartSQL to persist crisis events and resources.
* Move the routing engine to a Cerebras-powered inference endpoint for sub-100 ms responses.
* Pipe check-in updates to SmartMemory and push notifications via WorkOS or Twilio.
* Attach the `voice` module to ElevenLabs to provide a soothing, multilingual experience.

> ⚠️ **Note:** All datasets inside this repository are synthetic and meant exclusively for demonstration. Do not treat them as real-world crisis information.


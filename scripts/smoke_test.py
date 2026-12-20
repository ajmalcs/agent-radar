#!/usr/bin/env python3
"""Run lightweight registry validation and emit data/results.json."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.yaml"
OUT = ROOT / "data" / "results.json"


def parse_entries(text: str) -> list[dict]:
    entries: list[dict] = []
    current: dict | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("- name:"):
            if current:
                entries.append(current)
            current = {"name": line.split(":", 1)[1].strip(), "kind": "unknown", "agents": []}
        elif current and line.startswith("kind:"):
            current["kind"] = line.split(":", 1)[1].strip()
        elif current and line.startswith("agents:"):
            inside = line.split("[", 1)[1].rsplit("]", 1)[0]
            current["agents"] = [a.strip() for a in inside.split(",") if a.strip()]
    if current:
        entries.append(current)
    return entries


def main() -> int:
    entries = parse_entries(REGISTRY.read_text(encoding="utf-8"))
    results = []
    for entry in entries:
        results.append({
            "name": entry["name"],
            "kind": entry["kind"],
            "agents": {agent: "pending-live-run" for agent in entry["agents"]},
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {
                "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "entries": results,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(results)} entries to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

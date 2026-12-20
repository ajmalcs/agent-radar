#!/usr/bin/env python3
"""Validate registry/entries.yaml and emit data/results.json only when entries change."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.yaml"
OUT = ROOT / "data" / "results.json"
VALID_AGENTS = {"claude-code", "codex", "cursor", "gemini-cli", "ollama"}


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


def validate_entries(entries: list[dict]) -> None:
    if not entries:
        raise ValueError("Registry contains no entries.")
    seen: set[str] = set()
    for entry in entries:
        name = entry["name"]
        if not name or name in seen:
            raise ValueError(f"Duplicate or empty entry name: {name!r}")
        seen.add(name)
        if not entry["agents"]:
            raise ValueError(f"Entry {name!r} has no target agents.")
        unknown = [a for a in entry["agents"] if a not in VALID_AGENTS]
        if unknown:
            raise ValueError(f"Entry {name!r} references unsupported agents: {unknown}")


def main() -> int:
    entries = parse_entries(REGISTRY.read_text(encoding="utf-8"))
    validate_entries(entries)

    results = [
        {
            "name": entry["name"],
            "kind": entry["kind"],
            "agents": {agent: "pending-live-run" for agent in entry["agents"]},
        }
        for entry in entries
    ]

    existing_updated_at = None
    if OUT.exists():
        previous = json.loads(OUT.read_text(encoding="utf-8"))
        if previous.get("entries") == results:
            existing_updated_at = previous.get("updated_at")
            print(f"No entry changes detected ({len(results)} entries); keeping {OUT} unchanged.")
            return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {
                "updated_at": existing_updated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "entries": results,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(results)} validated entries to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

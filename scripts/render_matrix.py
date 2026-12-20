#!/usr/bin/env python3
"""Render MATRIX.md from data/results.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "data" / "results.json"
MATRIX = ROOT / "MATRIX.md"

AGENTS = ["claude-code", "codex", "cursor", "gemini-cli", "ollama"]


def main() -> int:
    payload = json.loads(RESULTS.read_text(encoding="utf-8"))
    lines = [
        "# agent-radar Compatibility Matrix",
        "",
        f"Last updated: `{payload['updated_at']}`",
        "",
        "| Entry | Kind | " + " | ".join(AGENTS) + " |",
        "| --- | --- | " + " | ".join(["---"] * len(AGENTS)) + " |",
    ]
    for row in payload["entries"]:
        cells = [row["agents"].get(a, "—") for a in AGENTS]
        lines.append(f"| `{row['name']}` | {row['kind']} | " + " | ".join(cells) + " |")
    MATRIX.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Rendered {MATRIX}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

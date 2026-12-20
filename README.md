<div align="center">

# agent-radar

**Daily-validated compatibility matrix tracking MCP servers across major coding agents.**

[![CI](https://github.com/ajmalcs/agent-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/ajmalcs/agent-radar/actions/workflows/ci.yml)
[![Daily Smoke Tests](https://github.com/ajmalcs/agent-radar/actions/workflows/daily-smoke-tests.yml/badge.svg)](https://github.com/ajmalcs/agent-radar/actions/workflows/daily-smoke-tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/python-%3E%3D3.11-3776AB?logo=python&logoColor=white)](./scripts/smoke_test.py)

</div>

---

## Why This Exists

MCP servers and coding-agent extensions behave differently across runtimes, and compatibility breaks quietly whenever agent CLIs or protocols change. `agent-radar` keeps a single declarative registry (`registry/entries.yaml`), validates it on a daily schedule, emits structured JSON (`data/results.json`), and renders a scannable [`MATRIX.md`](./MATRIX.md) covering `claude-code`, `codex`, `cursor`, `gemini-cli`, and `ollama`.

## Quickstart (under 60 seconds)

```bash
git clone https://github.com/ajmalcs/agent-radar.git
cd agent-radar

# Validate registry and update data/results.json (only when entries change)
python3 scripts/smoke_test.py

# Render MATRIX.md from data/results.json
python3 scripts/render_matrix.py
```

Output preview from [`MATRIX.md`](./MATRIX.md):

```markdown
| Entry | Kind | claude-code | codex | cursor | gemini-cli | ollama |
| --- | --- | --- | --- | --- | --- | --- |
| `modelcontextprotocol/server-filesystem` | mcp | pending-live-run | pending-live-run | pending-live-run | pending-live-run | pending-live-run |
| `modelcontextprotocol/server-github` | mcp | pending-live-run | pending-live-run | pending-live-run | — | pending-live-run |
| `modelcontextprotocol/server-fetch` | mcp | pending-live-run | — | pending-live-run | pending-live-run | pending-live-run |
```

## How It Works

```mermaid
flowchart LR
  A["registry/entries.yaml"] --> B["scripts/smoke_test.py"]
  B --> C{"Schema valid & changed?"}
  C -- "Invalid" --> D["Exit Code 1 (CI Fails)"]
  C -- "Valid" --> E["data/results.json"]
  E --> F["scripts/render_matrix.py"]
  F --> G["MATRIX.md"]
  H["Daily Workflow (07:00 UTC)"] --> B
  G --> I["Diff-only auto-commit"]
```

## Core Features

- **Zero-dependency Python tooling**: uses only the Python standard library.
- **Declarative registry validation**: rejects empty registries, duplicate entry names, empty agent lists, and unsupported agent identifiers.
- **Five supported agent columns**: `claude-code`, `codex`, `cursor`, `gemini-cli`, and `ollama`.
- **No noisy timestamp churn**: `scripts/smoke_test.py` preserves `updated_at` and skips rewriting `data/results.json` when parsed entries are unchanged.
- **Automated daily refresh** (`.github/workflows/daily-smoke-tests.yml`, `07:00 UTC`): runs validation, renders `MATRIX.md`, asserts all 5 agent columns are present, and commits only when real diffs exist.

## Setup & Configuration Guide

### Prerequisites
- Python `>= 3.11` (standard library only; no `pip install` required)

### Scripts
| Script | Purpose |
| :--- | :--- |
| `python3 scripts/smoke_test.py` | Parses and validates `registry/entries.yaml`, then writes `data/results.json` if entries changed. |
| `python3 scripts/render_matrix.py` | Reads `data/results.json` and writes the Markdown table to `MATRIX.md`. |

### Registry Format Example
[`registry/entries.yaml`](./registry/entries.yaml):

```yaml
entries:
  - name: modelcontextprotocol/server-filesystem
    kind: mcp
    agents: [claude-code, codex, cursor, gemini-cli, ollama]
```

Supported `agents` values: `claude-code`, `codex`, `cursor`, `gemini-cli`, `ollama`.

### Running Verification Locally
```bash
python3 scripts/smoke_test.py && python3 scripts/render_matrix.py
```

## Roadmap

- Add live smoke-test runner adapters for each supported agent runtime to replace `pending-live-run` placeholders.
- Expand `registry/entries.yaml` coverage across additional open-source MCP servers.
- Add structured error details and per-agent version metadata to `data/results.json`.

## Contributing

Contributions are welcome — see [CONTRIBUTING.md](./CONTRIBUTING.md) for instructions on submitting new registry entries.

## License

Released under the [MIT License](./LICENSE).

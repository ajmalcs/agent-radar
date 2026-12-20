# agent-radar

[![CI](https://github.com/ajmalcs/agent-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/ajmalcs/agent-radar/actions/workflows/ci.yml)
[![Daily Smoke Tests](https://github.com/ajmalcs/agent-radar/actions/workflows/daily-smoke-tests.yml/badge.svg)](https://github.com/ajmalcs/agent-radar/actions/workflows/daily-smoke-tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Daily-tested compatibility matrix tracking which agent skills and MCP servers actually install and run across major coding agents.

## Quickstart

```bash
python3 scripts/smoke_test.py
python3 scripts/render_matrix.py
```

## Compatibility Matrix

View the generated status table in [MATRIX.md](MATRIX.md) (backed by machine-readable `data/results.json`).

## Contributing

Add entries to `registry/entries.yaml` and open a PR — see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT © [ajmalcs](https://github.com/ajmalcs)

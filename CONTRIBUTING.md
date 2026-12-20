# Contributing to agent-radar

1. Add a new entry to `registry/entries.yaml` with `name`, `kind`, `repo`, and `agents`.
2. Run `python3 scripts/smoke_test.py && python3 scripts/render_matrix.py`.
3. Commit the updated `data/results.json` and `MATRIX.md` if applicable.

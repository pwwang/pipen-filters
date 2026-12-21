# Property tests for pipen-filters

These property tests encode general behavioural invariants restored by historical
bug-fix commits listed in `mapping.json`, covering path-string conversion in
`as_path` and TOML string round-trip/alias/parsing consistency.

Run them from the worktree root:

```bash
/home/pwwang/github/pipen-filters/.venv/bin/python -m pytest tests/property -p no:cacheprovider -o addopts="" -q
```

Tests use Hypothesis (`@given`) with `@settings(max_examples=50, deadline=None,
database=None)` so they are deterministic, offline and example-database-free.
`mapping.json` maps each historical fix commit to its invariant test, and
`MAPPING.md` is generated from it with per-test and per-commit details.

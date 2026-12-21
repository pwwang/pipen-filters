# Mapping: pipen-filters

- Repo: pipen-filters
- Branch: property-tests
- Base: origin/master
- Command: `/home/pwwang/github/pipen-filters/.venv/bin/python -m pytest tests/property -p no:cacheprovider -o addopts="" -q`
- Tests: 2

## Tests

### `tests/property/test_paths.py::test_as_path_uses_string_conversion`

- Invariant: as_path(x) is always equivalent to PanPath(str(x)) for strings, PathLike and str-only objects (including cloud URIs), and is idempotent.
- Primary fix: `8d489764d1ae20628df8af8f5a3d451866bc4cbc` — fix: ensure input is converted to string before creating PanPath
- Pre-fix commit: `04735d36d54563d452a64fa2a46b1390ad82261c`
- Pre-fix buggy behaviour the test should expose: Before the fix, `as_path` called `PanPath(pth)` directly on its argument. Objects that must be converted through `str()` could therefore diverge from `PanPath(str(pth))`: str-only objects carrying a cloud URI could raise, and PathLike objects whose `__str__` and `__fspath__` differ could yield a path based on `__fspath__` instead of the string form.
- Related commits: `8d489764d1ae20628df8af8f5a3d451866bc4cbc` — fix: ensure input is converted to string before creating PanPath
- Demonstrated: pending

### `tests/property/test_toml.py::test_toml_string_roundtrip_and_parse`

- Invariant: TOML string loading and dumping round-trip TOML-representable tables (including None via the null sentinel, unicode/dash keys and nested tables), agree across the toml/toml_dumps aliases, and parse spec-shaped TOML documents identically after re-dumping.
- Primary fix: `8724d318d2895e5233dc705a1478efa4cef93414` — 👽️ Use `tomlkit` instead of `toml` due to issue #387 of toml
- Pre-fix commit: `cec4a07af28245edfdff9b73b5db2ab048e329f8`
- Pre-fix buggy behaviour the test should expose: Before the fix, the TOML filters delegated TOML parsing/dumping to the `toml` package (which had issue #387) rather than `tomlkit`; the test expects TOML round-trips (with the `null` sentinel mapped to None), alias agreement between `toml` and `toml_dumps`, and spec-shaped TOML documents to parse consistently.
- Related commits: `8724d318d2895e5233dc705a1478efa4cef93414` — 👽️ Use `tomlkit` instead of `toml` due to issue #387 of toml
- Demonstrated: pending

## Commits

| sha | date | module | subject | test / reason |
|---|---|---|---|---|
| `8d489764d1ae20628df8af8f5a3d451866bc4cbc` | 2026-01-05 | `pipen_filters/filters.py` | fix: ensure input is converted to string before creating PanPath | `tests/property/test_paths.py::test_as_path_uses_string_conversion` |
| `8724d318d2895e5233dc705a1478efa4cef93414` | 2021-11-11 | `pipen_filters/filters.py` | 👽️ Use `tomlkit` instead of `toml` due to issue #387 of toml | `tests/property/test_toml.py::test_toml_string_roundtrip_and_parse` |

## New bugs discovered

While writing these tests a bug in the current code was found and is documented with a minimal reproducer in `tests/property/NEW_BUGS.md`; library code was not patched here:

- `toml_loads` does not restore `None` inside lists / arrays of tables

## Pre-fix verification (parent run)

Each test's `pre_fix_commit` was checked out in a temporary git worktree, `tests/property/` was copied there, and the test was run with the repository venv (`PYTHONPATH=<worktree>`). "failed" = an assertion failed on pre-fix code; "errored" = collection/import error because a symbol or API used by the test did not exist yet at the pre-fix commit. Raw results: `tests/property/verification.json`.

| test nodeid | pre-fix commit | result at pre-fix | observed |
|---|---|---|---|
| `tests/property/test_paths.py::test_as_path_uses_string_conversion` | `04735d36d54563d452a64fa2a46b1390ad82261c` | failed (assertion) at pre-fix | 1 failed in 0.70s |
| `tests/property/test_toml.py::test_toml_string_roundtrip_and_parse` | `cec4a07af28245edfdff9b73b5db2ab048e329f8` | errored at pre-fix | 1 error in 0.23s |

Summary: 2 mapped tests; errored: 1, failed (assertion): 1.

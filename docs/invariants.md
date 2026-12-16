# Implicit invariants — `pipen-filters`

Scope: `pipen-filters` template helper functions. These run inside every pipen template render and are prime candidates for memoization; `config` and `squote` contain counterexamples.

Status legend: **proven** = step-by-step argument from cited lines (plus tests where noted); **argued-only** = argued from cited lines and/or a bounded hypothesis search, not a proof; **counterexample found** = minimized failing case saved as an `xfail` test in `tests/test_invariants.py`; **unverified** = not established.

| ID | Invariant | Location | Status | Opt-relevant | Evidence |
|----|-----------|----------|--------|--------------|----------|
| INV-1 | `config(x, loader=None)` parses a non-file string as TOML when `loader` is omitted (docstring) | `pipen_filters/filters.py:602-628` | counterexample found | YES — callers may cache/assume TOML default; current code raises | Argument: docstring says 'if x is a string and is not a file path, then x will be loaded as a toml string if loader is not specified' (610-611), but lines 621-626 only handle `loader == 'toml'` or `'json'` and otherwise `raise ValueError(f'Unknown loader: {loader}')` with `loader=None`. Minimized `xfail` test `test_config_nonfile_string_defaults_to_toml` (`config('a = 1')`). |
| INV-2 | `squote(var)` always produces a single-quoted literal | `pipen_filters/filters.py:502-517` | counterexample found | No — output quoting correctness in rendered scripts | Argument: implementation is `repr(str(var))` (517); Python `repr` switches to double quotes when the string contains a single quote. `squote("it's")` returns `"it's"` (double-quoted); minimized `xfail` test `test_squote_always_single_quoted`. |
| INV-3 | `filename(p) + ext(p) == basename(p)` for ordinary basenames (no `ignore` list) | `pipen_filters/filters.py:75-99, 149-177, 179-200, 271-292` | proven | No | Argument: `_splitexit` with empty ignore is exactly `os.path.splitext(str(p))` (93-95); `filename` takes `basename(_splitexit(...)[0])` (292) and `ext` takes the extension with dot (200); `os.path.splitext` satisfies `head + tail == original`, and taking `name` only removes the directory prefix present equally in both sides. Passing hypothesis test `test_filename_plus_ext_is_basename` (100 examples). |
| INV-4 | `ext0(p) == ext(p)[1:]` and `ext(p)` is either empty or starts with `.` | `pipen_filters/filters.py:203-224` | proven | No | Argument: `ext0` literally returns `ext(...)[1:]` (224); `os.path.splitext` extensions either start with `.` or are empty (Python library contract) and `_splitexit` only swaps between split results. Covered by passing test `test_ext0_is_ext_without_dot`. |
| INV-5 | `isempty(p, ignore_ws=True)` reads the whole text and strips whitespace; a non-file returns `nonfile_as_empty` | `pipen_filters/filters.py:458-481` | proven | No | Argument: lines 474-476 return `nonfile_as_empty` if not a file; 478-479 compare `getsize == 0` when not ignoring whitespace; 481 return `read_text().strip() == ''`. Deterministic tests in `test_isempty_whitespace`. |
| INV-6 | `glob` returns a sorted list of string paths | `pipen_filters/filters.py:631-644` | proven | No | Argument: line 643 wraps `sorted([str(p) for p in PanPath(...).glob(...)])`. Deterministic test `test_glob_sorted`. |

## Details
### INV-1
- Invariant: `config(x, loader=None)` parses a non-file string as TOML when `loader` is omitted (docstring)
- Location: `pipen_filters/filters.py:602-628`
- Status: **counterexample found**
- Optimization relevance: YES — callers may cache/assume TOML default; current code raises
- Evidence: Argument: docstring says 'if x is a string and is not a file path, then x will be loaded as a toml string if loader is not specified' (610-611), but lines 621-626 only handle `loader == 'toml'` or `'json'` and otherwise `raise ValueError(f'Unknown loader: {loader}')` with `loader=None`. Minimized `xfail` test `test_config_nonfile_string_defaults_to_toml` (`config('a = 1')`).

### INV-2
- Invariant: `squote(var)` always produces a single-quoted literal
- Location: `pipen_filters/filters.py:502-517`
- Status: **counterexample found**
- Optimization relevance: No — output quoting correctness in rendered scripts
- Evidence: Argument: implementation is `repr(str(var))` (517); Python `repr` switches to double quotes when the string contains a single quote. `squote("it's")` returns `"it's"` (double-quoted); minimized `xfail` test `test_squote_always_single_quoted`.

### INV-3
- Invariant: `filename(p) + ext(p) == basename(p)` for ordinary basenames (no `ignore` list)
- Location: `pipen_filters/filters.py:75-99, 149-177, 179-200, 271-292`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: `_splitexit` with empty ignore is exactly `os.path.splitext(str(p))` (93-95); `filename` takes `basename(_splitexit(...)[0])` (292) and `ext` takes the extension with dot (200); `os.path.splitext` satisfies `head + tail == original`, and taking `name` only removes the directory prefix present equally in both sides. Passing hypothesis test `test_filename_plus_ext_is_basename` (100 examples).

### INV-4
- Invariant: `ext0(p) == ext(p)[1:]` and `ext(p)` is either empty or starts with `.`
- Location: `pipen_filters/filters.py:203-224`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: `ext0` literally returns `ext(...)[1:]` (224); `os.path.splitext` extensions either start with `.` or are empty (Python library contract) and `_splitexit` only swaps between split results. Covered by passing test `test_ext0_is_ext_without_dot`.

### INV-5
- Invariant: `isempty(p, ignore_ws=True)` reads the whole text and strips whitespace; a non-file returns `nonfile_as_empty`
- Location: `pipen_filters/filters.py:458-481`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: lines 474-476 return `nonfile_as_empty` if not a file; 478-479 compare `getsize == 0` when not ignoring whitespace; 481 return `read_text().strip() == ''`. Deterministic tests in `test_isempty_whitespace`.

### INV-6
- Invariant: `glob` returns a sorted list of string paths
- Location: `pipen_filters/filters.py:631-644`
- Status: **proven**
- Optimization relevance: No
- Evidence: Argument: line 643 wraps `sorted([str(p) for p in PanPath(...).glob(...)])`. Deterministic test `test_glob_sorted`.

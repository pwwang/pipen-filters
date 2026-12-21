# New bugs found in current code

## `toml_loads` does not restore `None` inside lists / arrays of tables

The `toml_loads` filter casts the `"null"` sentinel back to `None` only for
mapping values: `simpleconf.caster.cast` recurses into nested mappings but not
into lists. Dumping `None` inside a list emits `"null"` (via `rtoml`), and
loading it back leaves the string `"null"` instead of `None`, unlike the
top-level/nested-table cases.

Minimal reproducer:

```python
from pipen_filters.filters import FILTERS, toml_loads

text = FILTERS["toml_dumps"]({"a": [None]})
loaded = toml_loads(text)
```

Expected: `loaded == {"a": [None]}` (consistent with
`toml_loads(toml_dumps({"a": None})) == {"a": None}`).

Actual: `text == 'a = ["null"]\n'` and `loaded == {"a": ["null"]}`.

The same happens for arrays of tables: `toml_dumps({"a": [{"b": None}]})`
yields `[[a]]\nb = "null"\n` and `toml_loads(...)` yields
`{"a": [{"b": "null"}]}` instead of `{"a": [{"b": None}]}`.

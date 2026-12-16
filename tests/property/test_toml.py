"""Property tests for TOML filters."""

from hypothesis import given, settings
from hypothesis import strategies as st

from pipen_filters.filters import FILTERS, toml, toml_loads

toml_dumps = FILTERS["toml_dumps"]

SETTINGS = settings(max_examples=50, deadline=None, database=None)

KEY_ALPHABET = (
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_ .é中"
)
KEYS = st.text(alphabet=KEY_ALPHABET, max_size=8)

# "null" is the sentinel used for TOML's missing null type; avoid it as a
# literal string value so round-trip expectations stay unambiguous.
TEXT_VALUES = st.text(max_size=12).filter(lambda value: value != "null")
FLOATS = st.floats(
    min_value=-1e6, max_value=1e6, allow_nan=False, allow_infinity=False
)
SCALARS = st.one_of(
    st.none(),
    st.booleans(),
    st.integers(-10**6, 10**6),
    FLOATS,
    TEXT_VALUES,
)
LISTS = st.one_of(
    st.lists(TEXT_VALUES, max_size=4),
    st.lists(st.integers(-100, 100), max_size=4),
    st.lists(st.booleans(), max_size=4),
    st.lists(FLOATS, max_size=4),
)
LEAF_VALUES = st.one_of(SCALARS, LISTS)
TABLES = st.dictionaries(
    KEYS,
    st.one_of(
        LEAF_VALUES,
        st.dictionaries(KEYS, LEAF_VALUES, max_size=3),
    ),
    max_size=4,
)

# A finite set of spec-shaped documents, including unicode and dash keys,
# dotted keys, inline tables, multiline/literal strings and the null sentinel.
VALID_DOCUMENTS = [
    ("", {}),
    ("# only a comment\n", {}),
    ('title = "TOML Example"\n', {"title": "TOML Example"}),
    ("a.b = 1\nc = [1, 2, 3]\n", {"a": {"b": 1}, "c": [1, 2, 3]}),
    (
        '"dash-key" = "v"\n"服务器" = "中文"\n',
        {"dash-key": "v", "服务器": "中文"},
    ),
    ("[table]\nkey = true\n", {"table": {"key": True}}),
    ('inline = {x = 1, y = "z"}\n', {"inline": {"x": 1, "y": "z"}}),
    ('multi = """\nline1\nline2"""\n', {"multi": "line1\nline2"}),
    ("literal = 'C:\\Users\\nodejs'\n", {"literal": "C:\\Users\\nodejs"}),
    ('val = "null"\n', {"val": None}),
]


@SETTINGS
@given(TABLES)
def test_toml_string_roundtrip_and_parse(data):
    """TOML dumping and string loading round-trip tables, aliases, and valid docs."""
    text = toml_dumps(data)
    loaded = toml_loads(text)

    assert loaded == data
    assert toml(data) == text
    assert toml_dumps(loaded) == text
    assert toml_loads(toml_dumps(loaded)) == data

    for document, expected in VALID_DOCUMENTS:
        parsed = toml_loads(document)
        assert parsed == expected
        assert toml_loads(toml_dumps(parsed)) == expected

"""Property tests for path filters."""

from pathlib import PurePosixPath

from hypothesis import example, given, settings
from hypothesis import strategies as st
from panpath import PanPath

from pipen_filters.filters import as_path

SETTINGS = settings(max_examples=50, deadline=None, database=None)


class _StrOnly:
    """An object that can only be turned into a path through str()."""

    def __init__(self, value: str) -> None:
        self.value = value

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"_StrOnly({self.value!r})"


class _DivergentPathLike:
    """A PathLike whose __str__ and __fspath__ disagree."""

    def __init__(self, text: str, fspath: str) -> None:
        self.text = text
        self.fspath = fspath

    def __str__(self) -> str:
        return self.text

    def __fspath__(self) -> str:
        return self.fspath

    def __repr__(self) -> str:
        return f"_DivergentPathLike({self.text!r}, {self.fspath!r})"


BUCKET = st.from_regex(r"[A-Za-z0-9_-]{1,12}", fullmatch=True)
CLOUD_KEY_ALPHABET = "abcdefghijklmnopqrstuvwxyz0123456789 -_./é中"
CLOUD_URIS = st.builds(
    lambda bucket, key: f"gs://{bucket}/{key}",
    BUCKET,
    st.text(alphabet=CLOUD_KEY_ALPHABET, max_size=24),
)
LOCAL_TEXT = st.text(max_size=24)
LOCAL_PATHS = st.lists(st.text(max_size=8), max_size=4).map(
    lambda parts: PurePosixPath(*parts) if parts else PurePosixPath()
)

PATH_INPUTS = st.one_of(
    LOCAL_TEXT,
    LOCAL_PATHS,
    st.builds(_StrOnly, LOCAL_TEXT),
    st.builds(_StrOnly, CLOUD_URIS),
    st.builds(_DivergentPathLike, CLOUD_URIS, CLOUD_URIS),
)


@SETTINGS
@given(PATH_INPUTS)
@example(_StrOnly("gs://bucket/key.txt"))
@example(_DivergentPathLike("gs://bucket/from-str", "gs://bucket/from-fspath"))
@example(PurePosixPath("a") / "b.c")
def test_as_path_uses_string_conversion(value):
    """as_path always builds PanPath from str(value), for str, PathLike and cloud URIs."""
    result = as_path(value)
    expected = PanPath(str(value))

    assert isinstance(result, PanPath)
    assert str(result) == str(expected)
    assert result == expected

    # Idempotent and equivalent to pre-stringifying the input.
    assert as_path(result) == result
    assert as_path(str(value)) == result
    assert as_path(str(value)) == expected

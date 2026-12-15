import pytest
from hypothesis import given, settings, strategies as st

import pipen_filters.filters as F


@given(st.lists(st.text(alphabet="abc._", min_size=1, max_size=8), min_size=1, max_size=3))
@settings(max_examples=100, deadline=None)
def test_filename_plus_ext_is_basename(parts):
    p = "/".join(parts)
    assert F.filename(p) + F.ext(p) == F.basename(p)


def test_ext0_is_ext_without_dot():
    for p in ["a/b/c.txt", "a/b/c.tar.gz", "noext", "/x/.hidden", "foo."]:
        assert F.ext0(p) == F.ext(p)[1:]


def test_isempty_whitespace(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("  \n\t")
    assert F.isempty(f)
    assert not F.isempty(f, ignore_ws=False)
    assert F.isempty(tmp_path / "missing", nonfile_as_empty=True)
    assert not F.isempty(tmp_path / "missing")


def test_glob_sorted(tmp_path):
    for name in ["b.txt", "a.txt", "c.txt"]:
        (tmp_path / name).write_text(name)
    assert F.glob(tmp_path, "*.txt") == [str(tmp_path / n) for n in ["a.txt", "b.txt", "c.txt"]]


@pytest.mark.xfail(strict=True, reason=(
    "config() docstring says a non-file string is loaded as TOML when loader "
    "is omitted, but the code raises ValueError('Unknown loader: None')."
))
def test_config_nonfile_string_defaults_to_toml():
    assert dict(F.config("a = 1")) == {"a": 1}


@pytest.mark.xfail(strict=True, reason=(
    "squote() uses repr(str(var)), which switches to double quotes when the "
    "string contains a single quote, so it does not always single-quote."
))
def test_squote_always_single_quoted():
    assert F.squote("it's") == "'it\\'s'"

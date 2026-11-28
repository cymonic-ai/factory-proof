import pytest

from factory_proof import slugify, truncate


def test_slugify_joins_words_with_hyphens():
    assert slugify("Hello, World") == "hello-world"


def test_slugify_drops_leading_and_trailing_separators():
    assert slugify("  --Cymonic App Factory!  ") == "cymonic-app-factory"


def test_truncate_leaves_short_text():
    assert truncate("short", 10) == "short"


def test_truncate_cuts_and_adds_suffix():
    assert truncate("abcdefghij", 6) == "abc..."


def test_truncate_refuses_a_limit_below_the_suffix():
    with pytest.raises(ValueError):
        truncate("abc", 2)

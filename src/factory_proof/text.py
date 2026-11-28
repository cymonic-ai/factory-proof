"""Text helpers."""

import re

_NOT_WORD = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Lower-case ``text`` and join its words with hyphens: ``"Hello, World"`` -> ``"hello-world"``."""
    return _NOT_WORD.sub("-", text.lower()).strip("-")


def truncate(text: str, limit: int, suffix: str = "...") -> str:
    """Shorten ``text`` to at most ``limit`` characters, ending with ``suffix`` when cut."""
    if limit < len(suffix):
        raise ValueError("limit must be at least the suffix's length")
    if len(text) <= limit:
        return text
    return text[: limit - len(suffix)] + suffix

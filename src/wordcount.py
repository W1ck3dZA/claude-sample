"""Tiny text utilities used to exercise the CI pipeline."""

from collections import Counter
import re

_WORD = re.compile(r"[a-z0-9']+")


def tokenize(text: str) -> list[str]:
    """Split text into lowercase word tokens."""
    return _WORD.findall(text.lower())


def word_counts(text: str) -> dict[str, int]:
    """Count occurrences of each word in text."""
    return dict(Counter(tokenize(text)))


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most common words, ties broken alphabetically."""
    counts = word_counts(text)
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]

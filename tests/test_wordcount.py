import pytest

from src.wordcount import tokenize, top_words, word_counts


def test_tokenize_lowercases_and_strips_punctuation():
    assert tokenize("Hello, WORLD! Hello.") == ["hello", "world", "hello"]


def test_tokenize_keeps_apostrophes():
    assert tokenize("it's don't") == ["it's", "don't"]


def test_tokenize_empty_string():
    assert tokenize("") == []


def test_word_counts():
    assert word_counts("a b a c a b") == {"a": 3, "b": 2, "c": 1}


def test_top_words_orders_by_frequency():
    assert top_words("a b a c a b", n=2) == [("a", 3), ("b", 2)]


def test_top_words_breaks_ties_alphabetically():
    assert top_words("zebra apple", n=2) == [("apple", 1), ("zebra", 1)]


@pytest.mark.parametrize("n,expected_len", [(1, 1), (2, 2), (10, 3)])
def test_top_words_respects_n(n, expected_len):
    assert len(top_words("a b c", n=n)) == expected_len

import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("playgrounds", True),
        ("isogram", True),
        ("look", False),
        ("Adam", False),
        ("letter", False),
        ("hello", False),
        ("Alphabet", False),
        ("Programming", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected


@pytest.mark.parametrize(
    "word",
    [
        "Aab",
        "Mma",
        "AbCdEa",
        "PythonP",
        "HELLO",
    ],
)
def test_is_isogram_is_case_insensitive(word: str) -> None:
    assert is_isogram(word) is False


@pytest.mark.parametrize(
    "word",
    [
        "abc",
        "Python",
        "Mate",
        "World",
    ],
)
def test_is_isogram_with_unique_letters(word: str) -> None:
    assert is_isogram(word) is True

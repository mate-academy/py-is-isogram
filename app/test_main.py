import pytest
from app import main


def test_empty_word_is_isogram() -> None:
    assert main.is_isogram("") is True


@pytest.mark.parametrize(
    "word",
    [
        "Loken",
        "vulkaN",
        "ELDAR",
        "TaU",
        "playGRounds",
    ]
)
def test_is_isogram_case_insetsitive(word: str) -> None:
    assert main.is_isogram(word) is True


@pytest.mark.parametrize(
    "word,expected",
    [
        ("a", True),
        ("abc", True),
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("aa", False),
        ("aab", False),
        ("abca", False),
    ],
)
def test_is_isogram_works_correctly(word: str, expected: bool) -> None:
    assert main.is_isogram(word) == expected

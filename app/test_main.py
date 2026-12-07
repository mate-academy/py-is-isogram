import pytest
from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [("", True)]
)
def test_empty_string(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected


@pytest.mark.parametrize(
    "word, expected",
    [("people", False),
        ("apple", False)]
)
def test_consecutive_letters_or_not(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected


@pytest.mark.parametrize(
    "word, expected",
    [("Chicago", False)]
)
def test_case_insensitive(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected

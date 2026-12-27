import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("ab", True),
        ("aa", False),
        ("aA", False),
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("aba", False),
        ("AbCdEf", True),
        ("Python", True),
        ("Hello", False),
        ("Mama", False),
        ("ABCABC", False),
        ("abcdefghijklmnopqrstuvwxyz", True),
        ("abcdefghijklmnopqrstuvwxyza", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

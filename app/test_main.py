import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("ab", True),
        ("playgrounds", True),
        ("Dermatoglyphics", True),
        ("AbCdEf", True),
        ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", True),
        ("aa", False),
        ("look", False),
        ("banana", False),
        ("aba", False),
        ("Adam", False),
        ("aA", False),
        ("Mm", False),
        ("aBCdEFA", False),
        ("AAAA", False),
        ("abcdeff", False),
        ("abcbde", False),
        ("abcdefghijklmnopqrstuvwxyza", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

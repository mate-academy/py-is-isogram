import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("playgrounds", True),
        ("isogram", True),
        ("abcde", True),
        ("Dermatoglyphics", True),
        ("look", False),
        ("Adam", False),
        ("letter", False),
        ("hello", False),
        ("aba", False),
        ("Aa", False),
        ("Alphabet", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

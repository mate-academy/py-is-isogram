import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        ("", True),
        ("a", True),
        ("abc", True),
        ("isogram", True),
        ("Dermatoglyphics", True),
        ("aba", False),
        ("Aa", False),
        ("moOse", False),
        ("Alphabet", False),
        ("isIsogram", False),
        ("ABCabc", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

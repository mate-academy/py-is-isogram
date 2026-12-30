from app.main import is_isogram

import pytest


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("abcd", True),
        ("aBcD", True),
        ("ABCD", True),
        ("abcdd", False),
        ("abcdb", False),
        ("abcdD", False),
        ("abcdB", False),
    ]
)
def test_get_coin_combination(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected

from app.main import is_isogram

import pytest


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("play", True),
        ("PLAY", True),
        ("Check", False),
        ("Playground", True),
        ("Watch dogs", True),
        ("Witcher of the World", False),
        ("Assassins creed Odyssey", False),
    ],
)
def test_isogram(
        word: str,
        expected: bool,
) -> None:
    assert is_isogram(word) == expected


def test_consecutive_repeated_letters_are_not_isogram() -> None:
    assert is_isogram("aa") is False

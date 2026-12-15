import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected_bool",
    [
        ("playgrounds", True),
        ("look", False),
        ("clock", False),
        ("Adam", False),
        ("", True),
        ("a", True),
        ("A", True),
        ("Aa", False)
    ],
    ids=[
        "isogram word",
        "double letters next to each other",
        "double letters not next to each other",
        "case-insensitive letters",
        "empty string",
        "small letter",
        "capital letter",
        "case-insensitive next to each other",
    ]
)
def test_is_isogram(word: str, expected_bool: bool) -> None:
    assert is_isogram(word) == expected_bool

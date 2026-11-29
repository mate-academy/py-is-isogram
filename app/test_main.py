import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "text, expected",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("", True)
    ],
    ids=[
        "Test word that has no repeating letters is isogram",
        "Test word that has repeating letters is not isogram",
        "Test word that has repeating letters case insensitive is not isogram",
        "Test empty string is isogram",
    ]
)
def test_is_isogram(text: str, expected: bool) -> None:
    assert is_isogram(text) == expected

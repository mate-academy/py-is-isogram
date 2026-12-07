from app.main import is_isogram
import pytest


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("second", True),
        ("three", False),
        ("abaca", False),
        ("Adam", False),

    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

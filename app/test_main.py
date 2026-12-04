import pytest

from app import main


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("playgrounds", True),
        ("", True),
        ("a", True),
        ("look", False),
        ("trioat", False),
        ("Adam", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert main.is_isogram(word) is expected

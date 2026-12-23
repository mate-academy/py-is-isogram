import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        ("", True),
        ("A", True),
        ("playgrounds", True),
        ("MiXeD", True),
        ("look", False),
        ("letter", False),
        ("Adam", False),
        ("abca", False),
        ("aA", False),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

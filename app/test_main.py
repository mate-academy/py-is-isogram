import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        pytest.param("", True, id="empty string"),
        pytest.param("a", True, id="single letter"),
        pytest.param("playgrounds", True, id="all letters are unique"),
        pytest.param("look", False, id="consecutive repeating letters"),
        pytest.param("alpha", False, id="non-consecutive repeating letters"),
        pytest.param("Adam", False, id="same letter in different cases"),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

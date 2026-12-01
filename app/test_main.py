import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        pytest.param("", True, id="empty string"),
        pytest.param("playgrounds", True, id="no repeating letters"),
        pytest.param("look", False, id="consecutive repeating letters"),
        pytest.param("abca", False, id="non-consecutive repeating letters"),
        pytest.param("Adam", False, id="repeating letters in different case"),
    ]
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

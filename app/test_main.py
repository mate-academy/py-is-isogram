import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,is_word_isogram",
    [
        pytest.param("", True, id="empty string is an isogram"),
        pytest.param("a", True, id="single letter is an isogram"),
        pytest.param("playgrounds", True, id="all letters are different"),
        pytest.param("look", False, id="consecutive repeating letters"),
        pytest.param("radar", False, id="non-consecutive repeating letters"),
        pytest.param("Adam", False, id="same letter in different cases"),
    ]
)
def test_should_check_if_word_is_isogram(
        word: str,
        is_word_isogram: bool
) -> None:
    assert is_isogram(word) is is_word_isogram

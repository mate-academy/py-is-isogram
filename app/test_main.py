import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected",
    [
        ("playgrounds", True),
        ("", True),
        ("a", True),
        ("look", False),
        ("letter", False),
        ("Adam", False),
        ("Moon", False),
        ("Dermatoglyphics", True),
    ],
    ids=[
        "word with all different letters is an isogram",
        "empty string is an isogram",
        "single letter is an isogram",
        "consecutive repeated letters are not an isogram",
        "non-consecutive repeated letters are not an isogram",
        "same letter in different case is not an isogram",
        "uppercase and lowercase repeats are not an isogram",
        "long mixed-case word without repeats is an isogram",
    ]
)
def test_should_check_if_word_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected

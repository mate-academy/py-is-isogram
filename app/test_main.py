import pytest

from app.main import is_isogram


def test_empty_string_should_be_isogram() -> None:
    assert is_isogram("") is True


@pytest.mark.parametrize(
    "word",
    ["playgrounds", "Dermatoglyphics", "a"],
    ids=[
        "lowercase word without repeated letters",
        "mixed case word without repeated letters",
        "single letter",
    ],
)
def test_word_without_repeated_letters_should_be_isogram(word: str) -> None:
    assert is_isogram(word) is True


@pytest.mark.parametrize(
    "word",
    ["look", "Aardvark"],
    ids=[
        "repeated consecutive lowercase letters",
        "repeated consecutive letters with different case",
    ],
)
def test_consecutive_repeated_letters_should_not_be_isogram(
        word: str
) -> None:
    assert is_isogram(word) is False


@pytest.mark.parametrize(
    "word",
    ["isograms", "Adam"],
    ids=[
        "repeated non-consecutive lowercase letters",
        "repeated non-consecutive letters with different case",
    ],
)
def test_non_consecutive_repeated_letters_should_not_be_isogram(
        word: str
) -> None:
    assert is_isogram(word) is False

import pytest

from app import main


@pytest.mark.parametrize(
    "word",
    [
        "playgrounds",
        "abc",
        "a",
        "Python",
        "isogram",
        "AbCdEf",
    ],
)
def test_should_return_true_for_isograms(word: str) -> None:
    assert main.is_isogram(word) is True


@pytest.mark.parametrize(
    "word",
    [
        "look",
        "aa",
        "abca",
        "letter",
        "banana",
    ],
)
def test_should_return_false_for_words_with_repeating_letters(
    word: str,
) -> None:
    assert main.is_isogram(word) is False


def test_empty_string_should_be_isogram() -> None:
    assert main.is_isogram("") is True


@pytest.mark.parametrize(
    "word",
    [
        "Adam",
        "aA",
        "Aa",
        "Mmm",
        "abcB",
    ],
)
def test_should_be_case_insensitive(word: str) -> None:
    assert main.is_isogram(word) is False


@pytest.mark.parametrize(
    "word",
    [
        "abab",
        "abcabc",
        "xyzx",
    ],
)
def test_should_detect_non_consecutive_repeating_letters(word: str) -> None:
    assert main.is_isogram(word) is False


@pytest.mark.parametrize(
    "word",
    [
        123,
        None,
        ["a", "b"],
        1.5,
    ],
)
def test_incorrect_types_should_raise_type_error(word: object) -> None:
    with pytest.raises(TypeError):
        main.is_isogram(word)

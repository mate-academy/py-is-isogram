import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("", True),
    ],
)
def test_should_return_expected_result_for_task_examples(
    word: str,
    expected: bool,
) -> None:
    assert is_isogram(word) is expected


def test_should_return_true_when_word_is_empty_string() -> None:
    assert is_isogram("") is True


@pytest.mark.parametrize("word", ["a", "Z"])
def test_should_return_true_when_word_has_one_letter(word: str) -> None:
    assert is_isogram(word) is True


@pytest.mark.parametrize("word", ["aa", "look", "success"])
def test_should_return_false_when_repeated_letters_are_consecutive(
    word: str,
) -> None:
    assert is_isogram(word) is False


@pytest.mark.parametrize("word", ["abca", "Adam", "isograms"])
def test_should_return_false_when_repeated_letters_are_not_consecutive(
    word: str,
) -> None:
    assert is_isogram(word) is False


@pytest.mark.parametrize("word", ["aA", "Aa", "ABba", "Moom"])
def test_should_return_false_when_same_letter_has_different_case(
    word: str,
) -> None:
    assert is_isogram(word) is False


@pytest.mark.parametrize(
    "word",
    ["Dermatoglyphics", "ISOGRAM", "PlayGrounds"],
)
def test_should_return_true_when_isogram_has_mixed_case(word: str) -> None:
    assert is_isogram(word) is True


def test_should_return_true_when_word_contains_all_letters_once() -> None:
    assert is_isogram("abcdefghijklmnopqrstuvwxyz") is True


def test_should_return_false_when_long_word_has_repeated_letters() -> None:
    assert is_isogram("a" * 10000) is False


@pytest.mark.parametrize("word", [None, 123, ["a", "b"]])
def test_should_raise_attribute_error_when_word_has_incorrect_type(
    word: object,
) -> None:
    with pytest.raises(AttributeError):
        is_isogram(word)

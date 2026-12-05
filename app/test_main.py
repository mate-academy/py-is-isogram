from app import main
import pytest


@pytest.mark.parametrize(
    "word, expected",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("", True),
        ("sense", False),
        ("terrorist", False),
        ("k", True),
        ("komiK", False),
        ("KONG", True),
    ],
)
def test_should_return_true_when_word_is_isogram(word: str,
                                                 expected: bool) -> None:
    assert main.is_isogram(word) is expected


def test_should_raise_attribute_error_when_word_is_not_a_string() -> None:
    with pytest.raises(AttributeError):
        main.is_isogram(1)

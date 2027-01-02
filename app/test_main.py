import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [
        ("", True),
        ("playgrounds", True),
        ("Adam", False),
        ("look", False)
    ],
    ids=[
        "empty_string_is_true",
        "playgrounds_is_true",
        "Adam_is_false",
        "look_is_false"
    ]
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected


@pytest.mark.parametrize(
    "word",
    [
        (5),
        (None),
    ],
    ids=["5_is_attribute_error", "None_is_attribute_error"]
)
def test_is_isogram_rejects_incorrect_types(word: int | None) -> None:
    with pytest.raises(AttributeError):
        is_isogram(word)

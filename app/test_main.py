import pytest

import app.main as main_module


@pytest.mark.parametrize(
    "word,expected",
    [
        pytest.param(
            "",
            True,
            id="empty string"
        ),
        pytest.param(
            "a",
            True,
            id="single letter"
        ),
        pytest.param(
            "playgrounds",
            True,
            id="isogram lowercase"
        ),
        pytest.param(
            "BACKGROUND",
            True,
            id="isogram uppercase"
        ),
        pytest.param(
            "PlayGrounds",
            True,
            id="isogram mixed case"
        ),
        pytest.param(
            "look",
            False,
            id="repeated consecutive letters"
        ),
        pytest.param(
            "computer",
            True,
            id="all letters unique"
        ),
        pytest.param(
            "letter",
            False,
            id="two identical letters"
        ),
        pytest.param(
            "subdermatoglyphic",
            True,
            id="long isogram"
        ),
        pytest.param(
            "development",
            False,
            id="long word with repeated letters"
        ),
        pytest.param(
            "LETter",
            False,
            id="long word with different cases of the same letter"
        )
    ]
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert main_module.is_isogram(word) == expected

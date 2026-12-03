from app.main import is_isogram

import pytest


@pytest.mark.parametrize(
    "words, expected",
    [
        pytest.param('playgrounds', True, id="No repetition"),
        pytest.param('look', False, id="Double vowel"),
        pytest.param('Adam', False, id="Upper and lowercase repetition"),
        pytest.param('', True, id="empty string"),
    ],
)
def test_is_isogram(words: str, expected: bool) -> None:
    assert is_isogram(words) == expected

import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word, expected",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("", True),
        ("Anna", False),
        ("mam", False),
        ("I", True),
    ]
)
def test_should_check_isogram_correctly(
    word: str, expected: bool
) -> None:
    assert is_isogram(word) is expected

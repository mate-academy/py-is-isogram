import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        pytest.param("playgrounds", True, id="valid_isogram"),
        pytest.param("", True, id="empty_string"),
        pytest.param("a", True, id="single_letter"),
        pytest.param("moOse", False, id="consecutive_different_case"),
        pytest.param("aba", False, id="non_consecutive_repeat"),
        pytest.param("AbA", False, id="non_consecutive_different_case"),
        pytest.param("Adam", False, id="case_insensitive_repeat"),
    ],
)
def test_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) == expected

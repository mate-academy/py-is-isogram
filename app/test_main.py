import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word,expected_result",
    [
        pytest.param("", True, id="empty_string_is_isogram"),
        pytest.param("a", True, id="single_letter_is_isogram"),
        pytest.param("playgrounds", True, id="lowercase_isogram"),
        pytest.param("Dermatoglyphics", True, id="mixed_case_isogram"),
        pytest.param("look", False, id="consecutive_duplicate_letters"),
        pytest.param("banana", False, id="non_consecutive_duplicate_letters"),
        pytest.param("Adam", False, id="case_insensitive_first_and_third"),
        pytest.param("moOse", False, id="case_insensitive_consecutive_letters"),
        pytest.param("Abba", False, id="case_insensitive_first_and_last"),
    ],
)
def test_is_isogram(word: str, expected_result: bool) -> None:
    assert is_isogram(word) is expected_result

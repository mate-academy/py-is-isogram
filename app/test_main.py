from app.main import is_isogram
import pytest


# Test 1
@pytest.mark.parametrize("word, expected",
                         [
                             ("python", True),
                             ("hello", False),
                             ("abcda", False),
                             ("aA", False),
                             ("ABCD", True),
                             ("aaa", False),
                             (" ", True),
                             ("a", True),
                             ("abcd", True),

                         ],
                         ids=[
                             "all_unique_letters",
                             "is_repetition",
                             "is_start_finish_repetition",
                             "different_case_absence_repetition",
                             "all_capital_letters",
                             "all_small_letters",
                             "empty_string",
                             "one_letter_string",
                             "all_diff_elements"
                         ],
                         )
def test_should_determine_is_isogram(word: str, expected: bool) -> None:
    assert is_isogram(word) is expected


def test_should_determine_is_isogram_if_space() -> None:
    result = is_isogram("hi world")
    expected = True
    assert result is expected


def test_should_determine_is_isogram_different_language() -> None:
    result = is_isogram("привіт!")
    expected = True
    assert result is expected


def test_should_determine_is_isogram_string_longest() -> None:
    result = is_isogram("abc * 1000")
    expected = False
    assert result is expected

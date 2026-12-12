import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "word",
    [
        "hat",
        "comb"
    ]
)
def test_isogram(word: str) -> None:
    assert (
        is_isogram(word)
    )


@pytest.mark.parametrize(
    "word",
    [
        "hook",
        "graal"
    ]
)
def test_consecutive_repeating_letters(word: str) -> None:
    assert (
        not is_isogram(word)
    )


@pytest.mark.parametrize(
    "word",
    [
        "treasure",
        "lambda"
    ]
)
def test_non_consecutive_repeating_letters(word: str) -> None:
    assert (
        not is_isogram(word)
    )


@pytest.mark.parametrize(
    "word",
    [
        "trEasure",
        "lambdA"
    ]
)
def test_repeating_letters_with_different_case(word: str) -> None:
    assert (
        not is_isogram(word)
    )


@pytest.mark.parametrize(
    "word",
    [
        "",
    ]
)
def test_empty_string(word: str) -> None:
    assert (
        is_isogram(word)
    )

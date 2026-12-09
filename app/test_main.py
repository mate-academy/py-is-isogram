import pytest
from app import main

@pytest.mark.parametrize(
    "word,result",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("abca", False),
        ("", True),
        ("a", True),
    ]
)
def test_different_value(word: str, result: bool) -> None:
    assert main.is_isogram(word) == result

import pytest
from app import main

@pytest.mark.parametrize(
    "word,result",
    [
        ("playgrounds", True),
        ("look", False),
        ("Adam", False),
        ("", True),
    ]
)
def test_different_value(word: str, result: list) -> None:
    assert main.is_isogram(word) == result

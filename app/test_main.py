import pytest
from app import main


@pytest.mark.parametrize("value, expected", [
    ("bool", False),
    ("true", True),
    ("expected", False),
    ("BOOL", False),
    ("TRUE", True),
    ("bOol", False),
    ("", True),
])
def test_example(value: str, expected: bool) -> None:
    assert main.is_isogram(value) == expected

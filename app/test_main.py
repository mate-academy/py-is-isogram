import pytest

from app.main import is_isogram


@pytest.mark.parametrize(
    "text,result",
    [
        (
            "playgrounds",
            True,
        ),
        (
            "look",
            False,
        ),
        (
            "Adam",
            False,
        ),
        (
            "",
            True,
        ),
        (
            "Oclock",
            False,
        ),
        (
            "Joth Smith",
            False,
        ),
    ],
)
def test_correctness_of_the_is_isogram(
    text: str,
    result: bool,
) -> None:
    assert is_isogram(text) == result

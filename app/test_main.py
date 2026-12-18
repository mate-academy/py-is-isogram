from app.main import is_isogram
import pytest


@pytest.mark.parametrize(
    "text, result_bool",
    [
        pytest.param("", True, id="test should check empty input value"),
        pytest.param("look", False, id="test should check, "
                     "it is word 'look' is isogram"),
        pytest.param("lOOk", False, id="test should check, "
                     "it is word 'lOOk' is isogram"),
        pytest.param("Adam", False, id="test should check, "
                     "it is word 'Adam' is isogram"),
        pytest.param("playgrounds", True, id="test should check it "
                     "is word 'playgrounds' is isogram"),
        pytest.param("plaYgrOUnds", True, id="test should check, "
                     "it is word 'plaYgrOUnds' is isogram"),
        pytest.param("a", True, id="test should check, "
                     "it is one letter is isogram"),
        pytest.param("A", True, id="test should check, "
                     "it is one upper letter is isogram"),
        pytest.param("aa", False, id="test should check, "
                     "it is word 'aa' is isogram"),
        pytest.param("aA", False, id="test should check, "
                     "it is word 'aA' is isogram"),
    ]
)
def test_equal_result(text: str, result_bool: bool) -> None:
    assert is_isogram(text) == result_bool


@pytest.mark.parametrize(
    "word, expected_error",
    [
        pytest.param(12, TypeError),
    ]
)
def test_value_input_integer(
    word: int,
    expected_error: type[Exception],
) -> None:
    with pytest.raises(expected_error):
        is_isogram(word)

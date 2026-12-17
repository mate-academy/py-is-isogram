from app.main import is_isogram


def test_is_isogram() -> None:
    assert is_isogram("playgrounds") is True
    assert is_isogram("look") is False
    assert is_isogram("Adam") is False
    assert is_isogram("") is True


def test_is_isogram_case_insensitive() -> None:
    assert is_isogram("Mm") is False
    assert is_isogram("AbCd") is True


def test_is_isogram_repeated_letters() -> None:
    assert is_isogram("hello") is False
    assert is_isogram("Python") is True
    assert is_isogram("world") is True

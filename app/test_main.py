from app.main import is_isogram


def test_empty_string_is_isogram() -> None:
    assert is_isogram("") is True


def test_unique_letters_is_isogram() -> None:
    assert is_isogram("playgrounds") is True


def test_consecutive_letters_is_not_isogram() -> None:
    assert is_isogram("look") is False


def test_non_consecutive_letters_is_not_isogram() -> None:
    assert is_isogram("mom") is False


def test_is_case_insensitive() -> None:
    assert is_isogram("Adam") is False

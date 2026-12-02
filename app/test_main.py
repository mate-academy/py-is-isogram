import app.main as main


def test_isogram_positive() -> None:
    assert main.is_isogram("playgrounds") is True
    assert main.is_isogram("Dermatoglyphics") is True


def test_isogram_negative() -> None:
    assert main.is_isogram("look") is False
    assert main.is_isogram("aba") is False


def test_isogram_case_insensitive() -> None:
    assert main.is_isogram("moOse") is False
    assert main.is_isogram("Adam") is False


def test_empty_string_is_isogram() -> None:
    assert main.is_isogram("") is True


def test_single_character_is_isogram() -> None:
    assert main.is_isogram("a") is True
    assert main.is_isogram("A") is True

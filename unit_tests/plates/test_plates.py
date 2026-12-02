from unit_tests.plates.plates import is_valid


def test_length():
    assert is_valid("A") is False
    assert is_valid("ABCDEFG") is False
    assert is_valid("CS50") is True


def test_start_letters():
    assert is_valid("1234") is False
    assert is_valid("1ABC") is False
    assert is_valid("A1") is False


def test_zero_placement():
    assert is_valid("CS05") is False
    assert is_valid("CS50") is True


def test_numbers_position():
    assert is_valid("CS50P") is False
    assert is_valid("AAA222") is True


def test_punctuation_and_spaces():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
    assert is_valid("HI!") is False
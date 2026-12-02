from unit_tests.twttr.twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"


def test_mixed_case():
    assert shorten("What's your name?") == "Wht's yr nm?"


def test_numbers_and_punctuation():
    assert shorten("CS50") == "CS50"
    assert shorten("123!@#") == "123!@#"
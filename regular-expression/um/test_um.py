from um import count


def test_single_um():
    assert count("um") == 1
    assert count("um?") == 1


def test_case_insensitive():
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2


def test_substring_ignored():
    assert count("yummy") == 0
    assert count("instrument") == 0

from datetime import date
import pytest
from seasons import parse_date, minutes_lived, format_minutes


def test_parse_date_valid():
    assert parse_date("2000-01-01") == date(2000, 1, 1)


def test_parse_date_invalid():
    with pytest.raises(SystemExit):
        parse_date("January 1, 2000")
    with pytest.raises(SystemExit):
        parse_date("2000-13-01")


def test_minutes_lived():
    assert minutes_lived(date(2025, 1, 1), date(2026, 1, 1)) == 525600
    assert minutes_lived(date(2024, 1, 1), date(2025, 1, 1)) == 527040


def test_format_minutes():
    assert format_minutes(525600) == "Five hundred twenty-five thousand, six hundred minutes"

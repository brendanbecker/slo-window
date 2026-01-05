"""Unit tests covering window parsing requirements."""

import pytest

from slo_window.calculator import parse_window


def test_parse_window_days():
    assert parse_window("30d") == 30


def test_parse_window_hours_full_day():
    assert parse_window("24h") == 1
    assert parse_window("48h") == 2


def test_parse_window_handles_whitespace_and_case():
    assert parse_window(" 24H \n") == 1


@pytest.mark.parametrize(
    "window_str",
    ["", "   ", "30", "3w", "12h", "0d", "-5d", "24x"],
)
def test_parse_window_invalid_values(window_str):
    with pytest.raises(ValueError):
        parse_window(window_str)

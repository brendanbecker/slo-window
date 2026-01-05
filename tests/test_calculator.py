"""Unit tests covering calculator functionality."""

import pytest

from slo_window.calculator import calculate_error_budget, parse_window
from slo_window.models import SLOConfig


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


@pytest.mark.parametrize(
    ("target", "window_days", "expected_minutes"),
    [
        (99.9, 30, 43.2),
        (99.99, 30, 4.32),
        (99.95, 7, 5.04),
    ],
)
def test_calculate_error_budget_known_values(target, window_days, expected_minutes):
    config = SLOConfig(target=target, window_days=window_days)

    budget = calculate_error_budget(config)

    assert budget.total_minutes == pytest.approx(expected_minutes)
    assert budget.window_minutes == pytest.approx(window_days * 24 * 60)
    assert budget.target_decimal == pytest.approx(target / 100)


@pytest.mark.parametrize("target", [-1.0, 0.0])
def test_calculate_error_budget_rejects_non_positive_target(target):
    config = SLOConfig(target=target, window_days=30)

    with pytest.raises(ValueError) as excinfo:
        calculate_error_budget(config)

    assert "greater than 0" in str(excinfo.value)


def test_calculate_error_budget_rejects_full_target():
    config = SLOConfig(target=100.0, window_days=30)

    with pytest.raises(ValueError) as excinfo:
        calculate_error_budget(config)

    assert "less than 100" in str(excinfo.value)


def test_calculate_error_budget_rejects_non_positive_window():
    config = SLOConfig(target=99.9, window_days=0)

    with pytest.raises(ValueError) as excinfo:
        calculate_error_budget(config)

    assert "window_days must be positive" in str(excinfo.value)

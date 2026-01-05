"""Unit tests covering burn rate threshold calculations."""

import pytest

from slo_window.calculator import (
    DEFAULT_WINDOWS,
    calculate_burn_rates,
    calculate_error_budget,
    compute_all,
)
from slo_window.models import SLOConfig


def test_calculate_burn_rates_default_window_thresholds():
    config = SLOConfig(target=99.9, window_days=30)
    budget = calculate_error_budget(config)

    windows = calculate_burn_rates(budget, DEFAULT_WINDOWS)

    first = windows[0]
    error_budget_ratio = budget.total_minutes / budget.window_minutes
    expected_threshold = 14.4 * error_budget_ratio * 60

    assert first.name == "1h"
    assert first.duration_minutes == 60
    assert first.error_threshold_minutes == pytest.approx(expected_threshold)
    assert first.error_threshold_ratio == pytest.approx(expected_threshold / 60)
    assert first.error_threshold_ratio == pytest.approx(14.4 * error_budget_ratio)


def test_calculate_burn_rates_custom_window_ratio():
    config = SLOConfig(target=95.0, window_days=7)
    budget = calculate_error_budget(config)

    custom_windows = [("custom", 120, 2.5)]
    results = calculate_burn_rates(budget, custom_windows)

    calculated = results[0]
    error_budget_ratio = budget.total_minutes / budget.window_minutes
    expected_threshold = 2.5 * error_budget_ratio * 120

    assert calculated.error_threshold_minutes == pytest.approx(expected_threshold)
    assert calculated.error_threshold_ratio == pytest.approx(expected_threshold / 120)
    assert calculated.error_threshold_ratio == pytest.approx(2.5 * error_budget_ratio)


def test_compute_all_full_pipeline_default_windows():
    config = SLOConfig(target=99.9, window_days=30)

    result = compute_all(config)

    assert result.config == config
    assert result.budget.total_minutes == pytest.approx((1.0 - config.target / 100.0) * config.window_days * 24 * 60)
    assert len(result.windows) == len(DEFAULT_WINDOWS)

    first_window = result.windows[0]
    budget = calculate_error_budget(config)
    first_expected = 14.4 * (budget.total_minutes / budget.window_minutes) * 60
    assert first_window.name == "1h"
    assert first_window.error_threshold_minutes == pytest.approx(first_expected)


def test_compute_all_accepts_custom_windows():
    config = SLOConfig(target=99.0, window_days=7)
    custom_windows = [("custom", 120, 2.5)]

    result = compute_all(config, windows=custom_windows)

    assert len(result.windows) == 1
    assert result.windows[0].name == "custom"
    error_budget_ratio = result.budget.total_minutes / result.budget.window_minutes
    expected_threshold = 2.5 * error_budget_ratio * 120
    assert result.windows[0].error_threshold_minutes == pytest.approx(expected_threshold)

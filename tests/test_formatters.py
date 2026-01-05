"""Formatter unit tests."""

import json

import pytest

from slo_window.calculator import compute_all
from slo_window.formatters import format_json
from slo_window.models import SLOConfig


def test_format_json_structure_includes_all_fields():
    config = SLOConfig(target=99.9, window_days=30)
    result = compute_all(config)

    document = json.loads(format_json(result))

    assert document["slo_target"] == pytest.approx(config.target)
    assert document["window_days"] == config.window_days
    assert document["budget_consumption"] == pytest.approx(config.budget_consumption)
    assert document["error_budget_minutes"] == pytest.approx(result.budget.total_minutes)
    assert document["target_decimal"] == pytest.approx(result.budget.target_decimal)
    assert document["window_minutes"] == pytest.approx(result.budget.window_minutes)

    windows = document["windows"]
    assert isinstance(windows, list)
    assert len(windows) == len(result.windows)

    first_window = windows[0]
    expected_window = result.windows[0]
    assert first_window["name"] == expected_window.name
    assert first_window["duration_minutes"] == expected_window.duration_minutes
    assert first_window["burn_rate"] == pytest.approx(expected_window.burn_rate)
    assert first_window["threshold_minutes"] == pytest.approx(expected_window.error_threshold_minutes)
    assert first_window["threshold_ratio"] == pytest.approx(expected_window.error_threshold_ratio)
    assert first_window["threshold_seconds"] == pytest.approx(expected_window.error_threshold_minutes * 60)


def test_format_json_is_pretty_printed():
    config = SLOConfig(target=99.9, window_days=30)
    result = compute_all(config)

    output = format_json(result)
    assert output.count("\n") >= 3
    # Ensure indenting is present by looking for two spaces before a nested field
    assert "  \"windows\"" in output

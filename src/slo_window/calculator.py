"""Window parsing utilities for the SLO calculator."""

from __future__ import annotations

from slo_window.models import ErrorBudget, SLOConfig


def parse_window(window_str: str) -> int:
    """Return the window size in whole days from a window string.

    Supported formats are a positive integer followed by a unit suffix:
    * "d" for days
    * "h" for hours (must be a full day, e.g., "24h")
    """

    if not window_str or not isinstance(window_str, str):
        raise ValueError("window_str must be a non-empty string")

    normalized = window_str.strip().lower()
    if len(normalized) < 2:
        raise ValueError("window_str is too short to contain a value and unit")

    value_part, unit = normalized[:-1], normalized[-1]

    if not value_part.isdigit():
        raise ValueError("window_str value must be an integer")

    value = int(value_part)
    if value <= 0:
        raise ValueError("window duration must be positive")

    if unit == "d":
        return value

    if unit == "h":
        if value % 24 != 0:
            raise ValueError("hourly windows must be multiples of 24h")
        return value // 24

    raise ValueError("window_str must end with 'd' or 'h'")


def calculate_error_budget(config: SLOConfig) -> ErrorBudget:
    """Compute the error budget values for a given SLO configuration."""

    if config.window_days <= 0:
        raise ValueError(f"window_days must be positive; got {config.window_days}")

    if config.target <= 0.0:
        raise ValueError(f"SLO target must be greater than 0; got {config.target}")
    if config.target >= 100.0:
        raise ValueError(
            f"SLO target must be less than 100 because 100% leaves no error budget; got {config.target}"
        )

    target_decimal = config.target / 100.0
    window_minutes = config.window_days * 24 * 60
    total_minutes = (1.0 - target_decimal) * window_minutes

    return ErrorBudget(
        total_minutes=total_minutes,
        target_decimal=target_decimal,
        window_minutes=window_minutes,
    )

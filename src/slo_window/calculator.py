"""Window parsing utilities for the SLO calculator."""

from __future__ import annotations

from slo_window.models import AlertWindow, BurnRateResult, ErrorBudget, SLOConfig


DEFAULT_WINDOWS: list[tuple[str, int, float]] = [
    ("1h", 60, 14.4),
    ("6h", 360, 6.0),
    ("1d", 1440, 3.0),
    ("3d", 4320, 1.0),
]

_WINDOWS_BY_NAME = {name.lower(): (name, duration, burn_rate) for name, duration, burn_rate in DEFAULT_WINDOWS}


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


def parse_custom_windows(windows_str: str) -> list[tuple[str, int, float]]:
    """Parse comma-delimited window keys into full window configurations."""

    if windows_str is None:
        raise ValueError("windows_str must be provided")

    entries = [entry.strip() for entry in windows_str.split(",") if entry.strip()]
    if not entries:
        return []

    windows: list[tuple[str, int, float]] = []
    for entry in entries:
        normalized = entry.lower()
        if normalized not in _WINDOWS_BY_NAME:
            raise ValueError(f"Unknown window name '{entry}'")
        windows.append(_WINDOWS_BY_NAME[normalized])

    return windows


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


def calculate_burn_rates(budget: ErrorBudget, windows: list[tuple[str, int, float]]) -> list[AlertWindow]:
    """Build alert window thresholds based on the provided burn rates."""

    if windows is None:
        raise ValueError("windows must be provided")

    if budget.window_minutes <= 0:
        raise ValueError("budget.window_minutes must be positive")

    error_budget_ratio = budget.total_minutes / budget.window_minutes
    results: list[AlertWindow] = []

    for name, duration, burn_rate in windows:
        if duration <= 0:
            raise ValueError("window duration must be positive")
        if burn_rate <= 0:
            raise ValueError("burn_rate must be positive")

        threshold_minutes = burn_rate * error_budget_ratio * duration
        threshold_ratio = threshold_minutes / duration

        results.append(
            AlertWindow(
                name=name,
                duration_minutes=duration,
                burn_rate=burn_rate,
                error_threshold_minutes=threshold_minutes,
                error_threshold_ratio=threshold_ratio,
            )
        )

    return results


def compute_all(
    config: SLOConfig,
    windows: list[tuple[str, int, float]] | None = None,
) -> BurnRateResult:
    """Run the full burn rate pipeline for the provided SLO configuration."""

    active_windows = windows if windows is not None else DEFAULT_WINDOWS
    budget = calculate_error_budget(config)
    alert_windows = calculate_burn_rates(budget, active_windows)
    return BurnRateResult(config=config, budget=budget, windows=alert_windows)

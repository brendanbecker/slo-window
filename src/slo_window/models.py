"""Data models for the SLO error budget calculator."""

from dataclasses import dataclass, field


@dataclass
class SLOConfig:
    """Represents the configuration needed to compute an error budget."""

    target: float  # percentage (e.g., 99.9)
    window_days: int
    budget_consumption: float = field(default=0.02)


@dataclass
class ErrorBudget:
    """Holds the computed values for an error budget calculation."""

    total_minutes: float
    target_decimal: float
    window_minutes: float


@dataclass
class AlertWindow:
    """Represents an alerting window with its burn rate configuration."""

    name: str
    duration_minutes: int
    burn_rate: float
    error_threshold_minutes: float
    error_threshold_ratio: float


@dataclass
class BurnRateResult:
    """Aggregates burn rate calculations for a set of windows."""

    config: SLOConfig
    budget: ErrorBudget
    windows: list[AlertWindow]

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

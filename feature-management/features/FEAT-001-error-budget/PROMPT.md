# FEAT-001: Error Budget Calculator

## Overview

Implement the core error budget calculation module that converts an SLO target percentage and time window into actionable error budget values.

**Component**: calculator
**Priority**: P0
**Dependencies**: None (foundational feature)

## Background

Error budget is the maximum amount of unreliability allowed while still meeting an SLO:

```
error_budget = (1 - SLO_target) × time_window
```

For example, a 99.9% SLO over 30 days allows 43.2 minutes of downtime.

## Requirements

### Functional Requirements

1. Accept SLO target as percentage (e.g., 99.9)
2. Accept time window with unit suffix (e.g., "30d", "7d", "24h")
3. Calculate error budget in minutes
4. Return structured result with all intermediate values

### Non-Functional Requirements

1. Pure functions with no side effects
2. Input validation with clear error messages
3. Support for edge cases (100% SLO, very small windows)

## Tasks

### Section 1: Data Models

- [ ] Create `src/slo_window/models.py`
- [ ] Define `SLOConfig` dataclass:
  - `target: float` (percentage, e.g., 99.9)
  - `window_days: int`
  - `budget_consumption: float` (default 0.02)
- [ ] Define `ErrorBudget` dataclass:
  - `total_minutes: float`
  - `target_decimal: float` (0.999 for 99.9%)
  - `window_minutes: float`

### Section 2: Window Parsing

- [ ] Create `src/slo_window/calculator.py`
- [ ] Implement `parse_window(window_str: str) -> int`:
  - Parse "30d" → 30, "7d" → 7, "24h" → 1
  - Support days (d) and hours (h)
  - Raise `ValueError` for invalid formats
- [ ] Add unit tests for window parsing

### Section 3: Error Budget Calculation

- [ ] Implement `calculate_error_budget(config: SLOConfig) -> ErrorBudget`:
  - Convert target percentage to decimal
  - Calculate window in minutes
  - Calculate total error budget minutes
  - Return populated ErrorBudget
- [ ] Add unit tests with known values:
  - 99.9% / 30d = 43.2 minutes
  - 99.99% / 30d = 4.32 minutes
  - 99.95% / 7d = 5.04 minutes

### Section 4: Input Validation

- [ ] Validate target is between 0 and 100
- [ ] Validate target < 100 (100% = zero budget, warn)
- [ ] Validate window is positive
- [ ] Return helpful error messages

## Acceptance Criteria

- [ ] `calculate_error_budget` returns correct values for known inputs
- [ ] Window parsing handles days and hours
- [ ] Invalid inputs raise clear exceptions
- [ ] All calculations match Google SRE book formulas
- [ ] Unit test coverage > 90%

## Testing

- [ ] `tests/test_calculator.py` - Unit tests
- [ ] Test known values from SRE book
- [ ] Test edge cases (100%, 0%, negative)
- [ ] Test window parsing variants

## References

- Architecture: `docs/ARCHITECTURE.md` - Core Calculations section
- Google SRE Book: Chapter 4 - Service Level Objectives

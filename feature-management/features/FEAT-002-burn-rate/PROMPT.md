# FEAT-002: Burn Rate Computer

## Overview

Compute burn rates and error thresholds for multi-window SLO alerting. This feature takes the error budget from FEAT-001 and calculates appropriate burn rate multipliers and thresholds for standard alerting windows (1h, 6h, 1d, 3d).

**Component**: calculator
**Priority**: P0
**Dependencies**: FEAT-001 (Error Budget Calculator)

## Background

### Burn Rate

Burn rate measures how fast you're consuming error budget relative to a sustainable pace:
- **1x burn rate**: Consuming budget at exactly the sustainable rate (will exhaust at window end)
- **14.4x burn rate**: Consuming budget 14.4 times faster than sustainable

### Multi-Window Alerting

Different windows catch different failure modes:
- **Short window + high burn rate**: Catches fast outages quickly
- **Long window + low burn rate**: Catches slow degradation

### Standard Windows (Google SRE)

| Window | Burn Rate | Budget Consumed | Detection Time |
|--------|-----------|-----------------|----------------|
| 1h     | 14.4x     | 2%              | Fast burns     |
| 6h     | 6x        | 5%              | Medium burns   |
| 1d     | 3x        | 10%             | Slow burns     |
| 3d     | 1x        | 10%             | Very slow      |

## Requirements

### Functional Requirements

1. Accept error budget from FEAT-001
2. Calculate burn rates for configurable windows
3. Calculate error thresholds (minutes of errors to trigger alert)
4. Support custom window configurations

### Non-Functional Requirements

1. Composable with FEAT-001 output
2. Extensible for custom window sets
3. Clear documentation of formulas

## Tasks

### Section 1: Data Models

- [ ] Add to `src/slo_window/models.py`:
- [ ] Define `AlertWindow` dataclass:
  - `name: str` (e.g., "1h")
  - `duration_minutes: int`
  - `burn_rate: float`
  - `error_threshold_minutes: float`
  - `error_threshold_ratio: float` (for Prometheus)
- [ ] Define `BurnRateResult` dataclass:
  - `config: SLOConfig`
  - `budget: ErrorBudget`
  - `windows: list[AlertWindow]`

### Section 2: Window Configuration

- [ ] Define `DEFAULT_WINDOWS` constant:
  ```python
  DEFAULT_WINDOWS = [
      ("1h", 60, 14.4),
      ("6h", 360, 6.0),
      ("1d", 1440, 3.0),
      ("3d", 4320, 1.0),
  ]
  ```
- [ ] Implement `parse_custom_windows(windows_str: str) -> list[tuple]`:
  - Parse "1h,6h,1d" format
  - Return list of (name, minutes, burn_rate) tuples

### Section 3: Burn Rate Calculation

- [ ] Implement `calculate_burn_rates(budget: ErrorBudget, windows: list[tuple]) -> list[AlertWindow]`:
  - For each window, calculate error threshold
  - Formula: `threshold = burn_rate × error_budget_ratio × window_minutes`
  - Return list of AlertWindow objects
- [ ] Add unit tests with known values

### Section 4: Full Pipeline

- [ ] Implement `compute_all(config: SLOConfig, windows: list[tuple] = None) -> BurnRateResult`:
  - Calculate error budget (via FEAT-001)
  - Calculate burn rates for all windows
  - Return complete BurnRateResult
- [ ] Add integration test for full pipeline

## Acceptance Criteria

- [ ] Burn rates match Google SRE book recommendations
- [ ] Error thresholds are mathematically correct
- [ ] Custom windows are supported
- [ ] Full pipeline produces complete result
- [ ] Unit test coverage > 90%

## Testing

- [ ] `tests/test_burn_rate.py` - Unit tests
- [ ] Test default windows produce expected burn rates
- [ ] Test threshold calculations
- [ ] Test custom window parsing
- [ ] Test full pipeline integration

## References

- Architecture: `docs/ARCHITECTURE.md` - Core Calculations section
- FEAT-001: Error Budget Calculator
- Google SRE Book: Chapter 5 - Alerting on SLOs

# FEAT-002: Task Tracking

## Status: New

## Progress

### Section 1: Data Models
#### TASK-001: Define `AlertWindow` dataclass  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Declare `AlertWindow` with name, duration, burn_rate, and threshold fields
**Notes:** Added `AlertWindow` dataclass to `src/slo_window/models.py` to capture per-window configurations.

#### TASK-002: Define `BurnRateResult` dataclass  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Aggregate `SLOConfig`, `ErrorBudget`, and list of `AlertWindow` instances
**Notes:** Added `BurnRateResult` dataclass to represent aggregated burn rate outputs.

### Section 2: Window Configuration
#### TASK-003: Define `DEFAULT_WINDOWS` constant  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Expose `DEFAULT_WINDOWS` with the Google SRE defaults (1h, 6h, 1d, 3d)
**Notes:** Added the constant to `src/slo_window/calculator.py` to share canonical window tuples throughout the burn rate code.

#### TASK-004: Implement `parse_custom_windows()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Parse comma-delimited window identifiers into `(name, duration_minutes, burn_rate)` tuples
- Validate names against the default window set
**Notes:** Added `parse_custom_windows` to `src/slo_window/calculator.py` with normalization and validation logic that leverages the default window map.

### Section 3: Burn Rate Calculation
- [ ] Implement `calculate_burn_rates()`
- [ ] Add unit tests with known values

### Section 4: Full Pipeline
- [ ] Implement `compute_all()`
- [ ] Add integration test

## Acceptance Criteria
- [ ] Burn rates match SRE book
- [ ] Thresholds are correct
- [ ] Custom windows work
- [ ] Full pipeline works
- [ ] Test coverage > 90%

## Notes

_Updated as work progresses_

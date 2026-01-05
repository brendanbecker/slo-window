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
- [ ] Define `DEFAULT_WINDOWS` constant
- [ ] Implement `parse_custom_windows()`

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

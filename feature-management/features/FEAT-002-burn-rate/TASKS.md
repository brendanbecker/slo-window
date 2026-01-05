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
#### TASK-005: Implement `calculate_burn_rates()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Build thresholds for every configured window using the `burn_rate × error_budget_ratio × duration` formula
- Emit `AlertWindow` instances with both minute and Prometheus ratio representations
**Notes:** Added `calculate_burn_rates` in `src/slo_window/calculator.py`, guarding against invalid inputs and computing threshold ratios from the budget.

#### TASK-006: Add unit tests with known values  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Verify the default Google SRE windows yield the expected thresholds and ratios
- Confirm custom window tuples compute thresholds as expected
**Notes:** Added `tests/test_burn_rate.py` and ran `uv run pytest tests/test_calculator.py tests/test_burn_rate.py` (via `UV_CACHE_DIR=.uv-cache`, `PYTHONPATH=src`) to cover the new logic.

### Section 4: Full Pipeline
#### TASK-007: Implement `compute_all()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Calculate error budget via FEAT-001 and build windows using `calculate_burn_rates`
- Return a `BurnRateResult` that carries config, budget, and generated windows
**Notes:** Added `compute_all()` to `src/slo_window/calculator.py`, defaulting to `DEFAULT_WINDOWS` while accepting custom tuples and returning the aggregated dataclass.

#### TASK-008: Add integration test for full pipeline  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Assert `compute_all()` returns expected thresholds for Google SRE windows
- Verify custom window overrides still compute thresholds correctly
**Notes:** Added integration coverage in `tests/test_burn_rate.py` and executed `UV_CACHE_DIR=.uv-cache PYTHONPATH=src uv run pytest tests/test_calculator.py tests/test_burn_rate.py`.

## Acceptance Criteria
- [ ] Burn rates match SRE book
- [ ] Thresholds are correct
- [ ] Custom windows work
- [ ] Full pipeline works
- [ ] Test coverage > 90%

## Notes

_Updated as work progresses_

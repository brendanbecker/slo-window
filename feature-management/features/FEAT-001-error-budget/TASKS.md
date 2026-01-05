# FEAT-001: Task Tracking

## Status: New

## Progress

### Section 1: Data Models
### TASK-001: Create `src/slo_window/models.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Module hosts `SLOConfig` and `ErrorBudget` dataclasses as specified
- Structure is ready to serve the upcoming calculation logic
**Notes:** Added the package so downstream steps can import the models

### TASK-002: Define `SLOConfig` dataclass  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Includes `target: float`, `window_days: int`, and `budget_consumption: float` with default `0.02`
**Notes:** Field docstrings clarify the expected units and default behavior

### TASK-003: Define `ErrorBudget` dataclass  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Contains `total_minutes`, `target_decimal`, and `window_minutes` as floats
**Notes:** Lightweight dataclass records the key outcome values for the calculator

### Section 2: Window Parsing
### TASK-004: Create `src/slo_window/calculator.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Module hosts the window parsing helper so downstream services can import it
- File exists inside `src/slo_window` with an explanatory docstring
**Notes:** Added the calculator module to hold parsing and future calculation helpers

### TASK-005: Implement `parse_window()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Turns window strings like `30d` and `24h` into whole-day counts
- Raises `ValueError` for empty, malformed, or non-day-aligned hour strings
**Notes:** Ensures only positive durations and full-day hours are accepted, with clear errors

### TASK-006: Add unit tests for window parsing  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Tests cover day and hour parsing, whitespace/case handling, and invalid inputs
- Tests live in `tests/test_calculator.py`
**Notes:** pytest suite now exercises the new helper and guards bad inputs

### Section 3: Error Budget Calculation
### TASK-007: Implement `calculate_error_budget()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Converts the configured percentage target to a decimal
- Calculates window and error budget minutes using the new models
- Returns a populated `ErrorBudget` dataclass for downstream consumers
**Notes:** Pure function computes minutes for any supplied `SLOConfig`

### TASK-008: Add unit tests with known values  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Verifies 99.9% / 30d, 99.99% / 30d, and 99.95% / 7d budgets match the Google SRE references
- Ensures `window_minutes` and `target_decimal` are set correctly
**Notes:** Parameterized pytest coverage guards each known-good combination

### Section 4: Input Validation
### TASK-009: Validate SLO target range  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Rejects targets ≤ 0 with a clear error
- Rejects a 100% target because it leaves no error budget
**Notes:** Added guards in `calculate_error_budget` so the target must stay between 0 and 100.

### TASK-010: Ensure window duration is positive  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- `window_days` must be greater than zero before any calculations run
**Notes:** Calculates durations only after validating the configured window.

### TASK-011: Provide helpful validation errors  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Error messages explain why inputs are rejected (target bounds, no budget at 100%, and window positivity)
**Notes:** Added descriptive `ValueError` messaging and matching tests to keep behaviors obvious.

## Acceptance Criteria
- [ ] Calculations match known values
- [ ] Window parsing works
- [ ] Invalid inputs raise exceptions
- [ ] Test coverage > 90%

## Notes

_Updated as work progresses_

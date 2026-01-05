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
- [ ] Create `src/slo_window/calculator.py`
- [ ] Implement `parse_window()`
- [ ] Add unit tests for window parsing

### Section 3: Error Budget Calculation
- [ ] Implement `calculate_error_budget()`
- [ ] Add unit tests with known values

### Section 4: Input Validation
- [ ] Validate target range
- [ ] Validate window is positive
- [ ] Add helpful error messages

## Acceptance Criteria
- [ ] Calculations match known values
- [ ] Window parsing works
- [ ] Invalid inputs raise exceptions
- [ ] Test coverage > 90%

## Notes

_Updated as work progresses_

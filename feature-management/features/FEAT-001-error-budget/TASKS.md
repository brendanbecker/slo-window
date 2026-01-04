# FEAT-001: Task Tracking

## Status: New

## Progress

### Section 1: Data Models
- [ ] Create `src/slo_window/models.py`
- [ ] Define `SLOConfig` dataclass
- [ ] Define `ErrorBudget` dataclass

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

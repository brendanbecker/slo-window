# FEAT-003: Task Tracking

## Status: New

## Progress

### Section 1: Human Formatter
- [x] Create `src/slo_window/formatters.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Module path exists and exposes formatter utilities
**Notes:** Added a dedicated module with shared helpers for the human formatter.

- [x] Implement `format_human()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Header, error budget summary, and aligned table shown for each alert window
**Notes:** Function builds plain text output by default and reuses helper string formatting.

- [x] Add optional rich support  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Rich tables render with color styling when the dependency is available
**Notes:** Gracefully falls back to plain text when rich is unavailable.

### Section 2: JSON Formatter
- [ ] Implement `format_json()`
- [ ] Add unit test

### Section 3: Prometheus Formatter
- [ ] Implement `format_prometheus()`
- [ ] Add unit test

### Section 4: CLI Interface
- [ ] Create `src/slo_window/cli.py`
- [ ] Implement argument parsing
- [ ] Implement `main()`
- [ ] Create `__main__.py`

### Section 5: Entry Point
- [ ] Update `pyproject.toml`
- [ ] Test both invocation methods

## Acceptance Criteria
- [ ] Human format readable
- [ ] JSON format valid
- [ ] Prometheus format valid YAML
- [ ] CLI works
- [ ] --help works
- [ ] Errors are helpful
- [ ] Test coverage > 90%

## Notes

_Updated as work progresses_

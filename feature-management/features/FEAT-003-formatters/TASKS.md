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
- [x] Implement `format_json()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Emit every field from `BurnRateResult` (config, error budget, windows)
- Provide derived threshold seconds to match example schema
**Notes:** Added `format_json` that flattens the result into a descriptive payload and pretty-prints via `json.dumps`.

- [x] Add unit test  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- JSON test suite validates structure and derived values
- Output stays pretty-printed for readability
**Notes:** Added `tests/test_formatters.py` that parses the formatter output, checks all keys, and ensures indentation is preserved.

### Section 3: Prometheus Formatter
- [x] Implement `format_prometheus()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Emit Prometheus groups/comments that reference the provided service
- Each alert window becomes a recording rule with the correct ratio and burn rate labels
**Notes:** Produced multi-rule YAML with inline explanations, ratio comparisons, and service-scoped labels.

- [x] Add unit test  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Rules exist for every configured window and include the stringified ratio from `BurnRateResult`
- Formatter rejects empty service names and surfaces the service label in each rule
**Notes:** Added pytest coverage that parses the output string to ensure alerts, ratios, and labels appear per window.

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

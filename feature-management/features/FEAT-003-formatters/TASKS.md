# FEAT-003: Task Tracking

## Status: New

## Progress

### Section 1: Human Formatter
- [ ] Create `src/slo_window/formatters.py`
- [ ] Implement `format_human()`
- [ ] Add optional rich support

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

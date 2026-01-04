# FEAT-003: Output Formatters

## Overview

Implement output formatters for displaying burn rate results in multiple formats, plus the CLI interface that ties the entire tool together.

**Component**: formatters, cli
**Priority**: P0
**Dependencies**: FEAT-001 (Error Budget), FEAT-002 (Burn Rate)

## Requirements

### Output Formats

1. **Human** (default): Readable table with colors
2. **JSON**: Machine-readable for scripting
3. **Prometheus**: Recording rules YAML

### CLI Interface

Complete command-line interface with all arguments.

## Tasks

### Section 1: Human Formatter

- [ ] Create `src/slo_window/formatters.py`
- [ ] Implement `format_human(result: BurnRateResult) -> str`:
  - Header with SLO target and window
  - Error budget summary
  - Table with Window, Burn Rate, Threshold columns
  - Use rich library if available, fall back to plain text
- [ ] Add color coding (optional, if rich available)

Example output:
```
SLO Alert Thresholds: 99.9% over 30 days
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Error Budget: 43.2 minutes

Window    Burn Rate    Error Threshold
1h        14.4x        0.86 min (51.8 sec)
6h        6.0x         3.60 min (216 sec)
1d        3.0x         4.32 min (259 sec)
3d        1.0x         4.32 min (259 sec)
```

### Section 2: JSON Formatter

- [ ] Implement `format_json(result: BurnRateResult) -> str`:
  - Serialize BurnRateResult to JSON
  - Include all fields
  - Pretty-print with indentation
- [ ] Add unit test validating JSON structure

Example output:
```json
{
  "slo_target": 99.9,
  "window_days": 30,
  "error_budget_minutes": 43.2,
  "windows": [
    {
      "name": "1h",
      "burn_rate": 14.4,
      "threshold_minutes": 0.864,
      "threshold_seconds": 51.84
    }
  ]
}
```

### Section 3: Prometheus Formatter

- [ ] Implement `format_prometheus(result: BurnRateResult, service: str) -> str`:
  - Generate Prometheus recording rule YAML
  - Include comments with explanation
  - Require service name parameter
- [ ] Add unit test validating YAML structure

Example output:
```yaml
# SLO Alert Thresholds for api-gateway
# Target: 99.9% over 30 days
# Error Budget: 43.2 minutes

groups:
  - name: slo-api-gateway-burn-rate
    rules:
      - alert: SLOBurnRateHigh_1h
        expr: |
          (
            sum(rate(http_requests_total{service="api-gateway",status=~"5.."}[1h]))
            /
            sum(rate(http_requests_total{service="api-gateway"}[1h]))
          ) > 0.00144
        for: 2m
        labels:
          severity: critical
          window: 1h
          burn_rate: "14.4"
```

### Section 4: CLI Interface

- [ ] Create `src/slo_window/cli.py`
- [ ] Implement argument parsing:
  - `--target` (required): SLO target percentage
  - `--window` (default "30d"): SLO window
  - `--budget` (default "2%"): Budget consumption per alert
  - `--format` (default "human"): Output format
  - `--service`: Service name (required for prometheus)
  - `--windows`: Custom alert windows
- [ ] Implement `main()` function:
  - Parse arguments
  - Validate inputs
  - Compute burn rates
  - Format and print output
- [ ] Create `src/slo_window/__main__.py`:
  - Enable `python -m slo_window` execution

### Section 5: Entry Point

- [ ] Update `pyproject.toml` with script entry point:
  ```toml
  [project.scripts]
  slo-window = "slo_window.cli:main"
  ```
- [ ] Test both invocation methods:
  - `python -m slo_window --target 99.9`
  - `slo-window --target 99.9`

## Acceptance Criteria

- [ ] Human format is readable and correct
- [ ] JSON format is valid and parseable
- [ ] Prometheus format is valid YAML
- [ ] CLI accepts all documented arguments
- [ ] `--help` shows usage information
- [ ] Error messages are helpful
- [ ] Unit test coverage > 90%

## Testing

- [ ] `tests/test_formatters.py` - Formatter unit tests
- [ ] `tests/test_cli.py` - CLI argument parsing tests
- [ ] Test human output contains expected values
- [ ] Test JSON is valid
- [ ] Test Prometheus YAML is valid
- [ ] Test CLI error handling

## References

- Architecture: `docs/ARCHITECTURE.md` - CLI Interface section
- FEAT-001: Error Budget Calculator
- FEAT-002: Burn Rate Computer

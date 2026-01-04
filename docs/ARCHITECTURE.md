# slo-window Architecture

**Version**: 1.0
**Status**: Stage 4 Complete

---

## System Overview

slo-window is a stateless CLI tool that calculates multi-window burn rate alert thresholds. It takes SLO parameters as input and outputs correctly calculated thresholds in various formats.

```
┌─────────────────────────────────────────────────────────────────┐
│                        slo-window                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   INPUT                    PROCESS                    OUTPUT     │
│                                                                  │
│   --target 99.9    ──►   ┌──────────────┐    ──►   Human table  │
│   --window 30d           │   Calculator  │          JSON         │
│   --budget 2%            │              │          Prometheus    │
│                          └──────────────┘                        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                       COMPONENT DIAGRAM                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌─────────────┐                                                │
│   │    CLI      │  cli.py                                        │
│   │   (main)    │  - Argument parsing                            │
│   └──────┬──────┘  - Input validation                            │
│          │         - Output formatting dispatch                  │
│          │                                                       │
│          ▼                                                       │
│   ┌─────────────┐                                                │
│   │ Calculator  │  calculator.py                                 │
│   │             │  - Error budget calculation                    │
│   └──────┬──────┘  - Burn rate computation                       │
│          │         - Window threshold generation                 │
│          │                                                       │
│          ▼                                                       │
│   ┌─────────────┐                                                │
│   │  Formatter  │  formatters.py                                 │
│   │             │  - Human-readable table                        │
│   └─────────────┘  - JSON output                                 │
│                    - Prometheus recording rules                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Module Structure

```
slo_window/
├── __init__.py
├── __main__.py          # Entry point: python -m slo_window
├── cli.py               # Argument parsing, main()
├── calculator.py        # Core calculations
├── formatters.py        # Output formatters
└── models.py            # Data classes
```

---

## Data Models

### Input Parameters

```python
@dataclass
class SLOConfig:
    target: float           # e.g., 99.9 (percentage)
    window_days: int        # e.g., 30 (days)
    budget_consumption: float  # e.g., 0.02 (2% per alert)
```

### Calculated Results

```python
@dataclass
class ErrorBudget:
    total_minutes: float    # Total allowed downtime
    target_decimal: float   # 0.999 for 99.9%
    window_minutes: float   # Window in minutes

@dataclass
class AlertWindow:
    name: str               # "1h", "6h", etc.
    duration_minutes: int   # 60, 360, etc.
    burn_rate: float        # e.g., 14.4
    error_threshold_minutes: float  # Minutes of errors to trigger
    error_threshold_ratio: float    # As a ratio for Prometheus

@dataclass
class BurnRateResult:
    config: SLOConfig
    budget: ErrorBudget
    windows: list[AlertWindow]
```

---

## Core Calculations

### Error Budget Formula

```
error_budget_minutes = (1 - target_decimal) × window_minutes

Example:
  target = 99.9% = 0.999
  window = 30 days = 43,200 minutes
  error_budget = (1 - 0.999) × 43,200 = 43.2 minutes
```

### Burn Rate Formula

```
burn_rate = (budget_consumption × window_minutes) / (alert_window_minutes × error_budget_ratio)

Simplified for standard approach:
  burn_rate = window_minutes / (alert_window_minutes × hours_to_consume_budget)
```

### Standard Alert Windows

Based on Google SRE book recommendations:

| Window | Burn Rate | Budget Consumed | Use Case |
|--------|-----------|-----------------|----------|
| 1h     | 14.4x     | 2%              | Fast burn detection |
| 6h     | 6x        | 5%              | Medium burn |
| 1d     | 3x        | 10%             | Slow burn |
| 3d     | 1x        | 10%             | Very slow burn |

### Threshold Calculation

```
error_threshold = burn_rate × error_budget_ratio × alert_window_minutes

Example (1h window, 99.9% SLO, 30d window):
  error_budget_ratio = 0.001 (for 99.9%)
  error_threshold = 14.4 × 0.001 × 60 = 0.864 minutes
```

---

## CLI Interface

### Basic Usage

```bash
# Minimal (uses defaults: 30d window, 2% budget consumption)
slo-window --target 99.9

# With custom window
slo-window --target 99.9 --window 7d

# With custom budget consumption per alert
slo-window --target 99.95 --budget 5%

# JSON output for scripting
slo-window --target 99.9 --format json

# Prometheus recording rules
slo-window --target 99.9 --format prometheus --service api-gateway
```

### Arguments

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--target` | float | required | SLO target percentage (e.g., 99.9) |
| `--window` | str | "30d" | SLO window (e.g., 7d, 30d) |
| `--budget` | str | "2%" | Budget consumption per alert |
| `--format` | str | "human" | Output format: human, json, prometheus |
| `--service` | str | None | Service name (required for prometheus format) |
| `--windows` | str | "1h,6h,1d,3d" | Custom alert windows |

### Output Examples

**Human (default)**:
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

**JSON**:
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

**Prometheus**:
```yaml
groups:
  - name: slo-api-gateway
    rules:
      - record: slo:error_budget:ratio
        expr: 1 - (sum(rate(http_requests_total{status=~"5.."}[1h])) / sum(rate(http_requests_total[1h])))
        labels:
          service: api-gateway
          window: 1h
          burn_rate: "14.4"
```

---

## Error Handling

| Error | Handling |
|-------|----------|
| Target < 0 or > 100 | Exit with error message |
| Target = 100 | Warning: "100% SLO means zero error budget" |
| Invalid window format | Exit with format help |
| Invalid budget format | Exit with format help |
| Prometheus without service | Exit requesting --service |

---

## Technology Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| CLI Framework | argparse | Standard library, no dependencies |
| Formatting | rich (optional) | Better tables, can fall back to plain |
| Data Classes | dataclasses | Clean models, Python 3.11 native |
| Testing | pytest | Standard, simple |
| Packaging | uv + pyproject.toml | Modern Python packaging |

---

## Testing Strategy

### Unit Tests

```
tests/
├── test_calculator.py    # Core calculation tests
├── test_formatters.py    # Output format tests
├── test_cli.py           # Argument parsing tests
└── test_models.py        # Data model tests
```

### Key Test Cases

1. **Calculator**
   - Error budget matches known values (99.9% / 30d = 43.2 min)
   - Burn rates match Google SRE book examples
   - Edge cases: 100% SLO, very short windows

2. **Formatters**
   - Human output is readable
   - JSON is valid and parseable
   - Prometheus YAML is valid

3. **CLI**
   - All argument combinations work
   - Error messages are helpful
   - Exit codes are correct

---

## Future Enhancements (Out of Scope for MVP)

- Multiple SLI types (latency, throughput)
- Config file support
- Interactive mode
- Direct Prometheus/Alertmanager integration
- SLO definition file generation (sloth-compatible)

---

*Architecture Version: 1.0*
*Ready for: Feature Generation (Stage 5)*

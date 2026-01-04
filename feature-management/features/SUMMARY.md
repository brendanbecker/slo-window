# Features Summary

## Overview

slo-window has 3 features that together implement a complete CLI tool for calculating multi-window burn rate alert thresholds.

## Features

### FEAT-001: Error Budget Calculator
**Status**: New | **Priority**: P0 | **Effort**: Small

Core calculation module that converts SLO target and window into error budget values. Foundation for all other features.

**Key Deliverables**:
- `SLOConfig` and `ErrorBudget` data models
- `parse_window()` function
- `calculate_error_budget()` function

---

### FEAT-002: Burn Rate Computer
**Status**: New | **Priority**: P0 | **Effort**: Small

Computes burn rates and thresholds for multi-window alerting. Builds on FEAT-001.

**Key Deliverables**:
- `AlertWindow` and `BurnRateResult` data models
- `DEFAULT_WINDOWS` configuration
- `calculate_burn_rates()` function
- `compute_all()` pipeline function

---

### FEAT-003: Output Formatters
**Status**: New | **Priority**: P0 | **Effort**: Small

Output formatting and CLI interface. Ties everything together.

**Key Deliverables**:
- Human-readable table formatter
- JSON formatter
- Prometheus recording rules formatter
- CLI with argument parsing
- Entry points for installation

---

## Total Effort

| Component | Effort |
|-----------|--------|
| FEAT-001  | Small  |
| FEAT-002  | Small  |
| FEAT-003  | Small  |
| **Total** | **~2-3 hours with AI assistance** |

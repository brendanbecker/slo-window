# CLAUDE.md - slo-window

## Project Overview

**slo-window** is a CLI tool that calculates multi-window burn rate thresholds for SLO alerting. It helps SRE teams set up correct alert thresholds based on their specific SLO targets.

## Project Status

**Current Stage**: Features Generated (Stage 5)

Following Context Engineering Methodology:
- [x] Stage 1: Ideation (complete)
- [x] Stage 2: Deep Research (skipped - domain understood)
- [x] Stage 3: Document Parsing (skipped)
- [x] Stage 4: Architecture Generation (complete)
- [x] Stage 5: Feature Generation (complete)
- [ ] Stage 6: Implementation

## Key Documents

| Document | Purpose |
|----------|---------|
| `docs/PROJECT_SUMMARY.md` | Goals, scope, features, success criteria |
| `docs/ARCHITECTURE.md` | Technical architecture, components, calculations |
| `CONTEXT_ENGINEERING_METHODOLOGY.md` | Development methodology |

## Purpose

This project serves as a **demo project** for the agent-toolkit. The goal is to:
1. Show agents implementing real, useful software
2. Demonstrate the full agent workflow (scan → process → test → commit)
3. Produce a tool with genuine value for SRE teams

## Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.11+ |
| CLI | argparse or click |
| Formatting | rich (optional) |
| Testing | pytest |

## Commands

```bash
# Run the tool
uv run python -m slo_window --target 99.9 --budget-consumption 2%

# Run tests
uv run pytest

# Run linter
uv run ruff check .
```

## Features (3 total)

1. **FEAT-001**: Error Budget Calculator - Calculate total error budget
2. **FEAT-002**: Burn Rate Computer - Compute burn rates for windows
3. **FEAT-003**: Output Formatter - Human, JSON, Prometheus formats

---

*Demo Project for agent-toolkit*
*Part of WIZARD Phase 0 demonstration*

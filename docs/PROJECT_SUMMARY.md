# slo-window - Multi-Window Burn Rate Calculator

**Status**: Stage 1 - Ideation Complete

---

## Problem Statement

Setting up multi-window SLO alerting requires calculating burn rate thresholds for different time windows (1h, 6h, 24h, etc.). Getting these calculations wrong leads to either:
- **Alert fatigue**: Thresholds too sensitive, alerts fire constantly
- **Missed incidents**: Thresholds too loose, problems go unnoticed

Currently, SREs either:
- Do napkin math (error-prone)
- Copy thresholds from blog posts (may not fit their SLO)
- Skip multi-window alerting entirely (bad practice)

## Solution

A simple CLI tool that calculates correct burn rate thresholds for multi-window alerting based on your specific SLO target and budget consumption preferences.

```bash
$ slo-window --target 99.9 --budget-consumption 2%

Alert Windows for 99.9% SLO (2% budget per alert)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Window     Burn Rate    Error Threshold
1h         14.4x        0.864 minutes
6h         6.0x         5.18 minutes
24h        1.0x         1.44 minutes
3d         1.0x         4.32 minutes
```

## Target Users

- SRE teams setting up SLO alerting
- Platform teams building monitoring templates
- Anyone implementing Google's multi-window burn rate approach

## Core Concepts

### Error Budget
The maximum allowed unreliability: `(1 - SLO_target) × time_window`

### Burn Rate
How fast you're consuming error budget relative to a sustainable pace:
- 1x = consuming budget at exactly the sustainable rate
- 14.4x = consuming budget 14.4 times faster than sustainable

### Multi-Window Alerting
Using multiple time windows with different burn rates to catch both:
- Fast burns (short window, high threshold) - catch outages quickly
- Slow burns (long window, low threshold) - catch degradation

## Features (MVP)

| ID | Feature | Description |
|----|---------|-------------|
| FEAT-001 | Error Budget Calculator | Calculate total error budget from SLO target and window |
| FEAT-002 | Burn Rate Computer | Compute burn rates for standard alerting windows |
| FEAT-003 | Output Formatter | Output thresholds in human, JSON, and Prometheus formats |

## Non-Goals (MVP)

- No SLO tracking over time (use Nobl9 for that)
- No integration with monitoring systems (output only)
- No persistent configuration (stateless CLI)
- No complex SLI definitions (availability-based only)

## Success Criteria

1. Correctly calculates thresholds matching Google SRE book formulas
2. Outputs in formats usable by Prometheus/Alertmanager
3. Simple enough to use without reading docs
4. Valuable enough that team uses it Monday

## Technical Constraints

- Python 3.11+
- No external dependencies beyond standard library (maybe `rich` for formatting)
- Single-file possible, but structured for demo purposes
- Compatible with agent-toolkit for demo

## Relationship to WIZARD

slo-window demonstrates the agent-toolkit workflow:
1. Agents scan the backlog, prioritize features
2. Agents implement features one by one
3. Agents run tests, file bugs, iterate
4. Result: working software built by agents

The demo narrative: "We built this tool using the Phase 0 toolkit. Now imagine this applied to WIZARD's skills."

---

## Output of Ideation

### Deep Research Prompt

For Stage 2, research the following:

1. **Google SRE Multi-Window Alerting**
   - Exact formulas for burn rate calculation
   - Standard window combinations (1h/6h, 5m/1h, etc.)
   - Budget consumption percentages per alert

2. **Prometheus/Alertmanager Integration**
   - Recording rule format for burn rates
   - Alert rule templates
   - Label conventions

3. **Existing Tools**
   - sloth (https://github.com/slok/sloth)
   - pyrra (https://github.com/pyrra-dev/pyrra)
   - What do they do? How is slo-window different?

4. **CLI Design Patterns**
   - Argument parsing best practices
   - Output formatting (human vs machine readable)
   - Error handling for invalid inputs

---

*Document Version: 1.0*
*Stage: Ideation Complete*
*Next: Deep Research (optional for demo) or skip to Architecture*

# Feature Requests

**Project**: slo-window
**Last Updated**: 2026-01-04

## Summary Statistics
- Total Features: 4
- New: 1
- In Progress: 0
- Completed: 3

## Feature List

| ID | Title | Priority | Status | Component | Dependencies |
|----|-------|----------|--------|-----------|--------------|
| FEAT-001 | Error Budget Calculator | P0 | completed | calculator | None |
| FEAT-002 | Burn Rate Computer | P0 | completed | calculator | FEAT-001 |
| FEAT-003 | Output Formatters | P0 | completed | formatters | FEAT-001, FEAT-002 |
| FEAT-004 | Add batch preset runner for slo-window combos | P2 | new | cli | None |

## Dependency Graph

```
FEAT-001 (Error Budget)
    │
    ├──► FEAT-002 (Burn Rate)
    │        │
    │        ▼
    └──────► FEAT-003 (Formatters)
```

## Implementation Order

Based on dependencies, implement in this order:
1. FEAT-001: Error Budget Calculator
2. FEAT-002: Burn Rate Computer
3. FEAT-003: Output Formatters

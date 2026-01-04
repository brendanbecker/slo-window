# FEAT-002: Implementation Plan

## Approach

Build on FEAT-001's error budget calculation. Add burn rate computation for multiple alerting windows.

## Implementation Order

1. **Models** - Add AlertWindow and BurnRateResult dataclasses
2. **Constants** - Define default window configurations
3. **Calculation** - Implement burn rate and threshold math
4. **Pipeline** - Wire together with FEAT-001

## Key Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Default windows | 1h/6h/1d/3d | Google SRE standard |
| Burn rate source | Hardcoded per window | Standard values, not computed |
| Custom windows | Parse string format | CLI-friendly |

## Formulas

### Error Threshold
```
threshold_minutes = burn_rate × (1 - target) × window_minutes
```

### Error Ratio (for Prometheus)
```
threshold_ratio = burn_rate × (1 - target)
```

## File Changes

```
src/slo_window/
├── models.py        # Add AlertWindow, BurnRateResult
└── calculator.py    # Add burn rate functions

tests/
├── test_calculator.py  # Existing
└── test_burn_rate.py   # Create
```

## Test Values

For 99.9% SLO over 30 days:

| Window | Burn Rate | Threshold |
|--------|-----------|-----------|
| 1h     | 14.4x     | 0.864 min |
| 6h     | 6.0x      | 3.6 min   |
| 1d     | 3.0x      | 4.32 min  |
| 3d     | 1.0x      | 4.32 min  |

## Risks

| Risk | Mitigation |
|------|------------|
| Formula errors | Cross-check with SRE book |
| Window overlap | Document that windows are independent |

## Definition of Done

- [ ] All PROMPT.md tasks completed
- [ ] Tests passing
- [ ] Integrates cleanly with FEAT-001
- [ ] TASKS.md updated

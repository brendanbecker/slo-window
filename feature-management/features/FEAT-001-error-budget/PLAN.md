# FEAT-001: Implementation Plan

## Approach

This is the foundational feature. Start with data models, then implement calculation logic with comprehensive tests.

## Implementation Order

1. **Models first** - Define data structures before logic
2. **Parsing** - Window string parsing is isolated and testable
3. **Core calculation** - Main logic depends on models and parsing
4. **Validation** - Add guardrails after core works

## Key Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Dataclasses vs Pydantic | dataclasses | Fewer dependencies, stdlib |
| Window units | days and hours | Covers common SLO windows |
| Error handling | ValueError | Standard Python pattern |

## File Changes

```
src/slo_window/
├── __init__.py      # Create, export public API
├── models.py        # Create, define dataclasses
└── calculator.py    # Create, implement calculations

tests/
└── test_calculator.py  # Create, unit tests
```

## Test Strategy

Use known values from Google SRE book as ground truth:

| Target | Window | Expected Budget |
|--------|--------|-----------------|
| 99.9%  | 30d    | 43.2 min        |
| 99.99% | 30d    | 4.32 min        |
| 99.95% | 7d     | 5.04 min        |

## Risks

| Risk | Mitigation |
|------|------------|
| Floating point precision | Round to reasonable precision (2 decimal places) |
| Window parsing edge cases | Comprehensive test coverage |

## Definition of Done

- [ ] All PROMPT.md tasks completed
- [ ] Tests passing
- [ ] No linter errors
- [ ] TASKS.md updated

# FEAT-003: Implementation Plan

## Approach

Implement formatters first (isolated, testable), then build CLI that orchestrates everything.

## Implementation Order

1. **Human formatter** - Most used, validate output looks good
2. **JSON formatter** - Simple serialization
3. **Prometheus formatter** - Template-based generation
4. **CLI** - Wire everything together
5. **Entry points** - Make it installable

## Key Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Rich dependency | Optional | Works without, looks better with |
| Prometheus template | Hardcoded | Standard format, rarely customized |
| Argument parser | argparse | No external dependencies |

## File Changes

```
src/slo_window/
├── __init__.py      # Update exports
├── __main__.py      # Create for -m invocation
├── cli.py           # Create CLI
└── formatters.py    # Create formatters

tests/
├── test_formatters.py  # Create
└── test_cli.py         # Create

pyproject.toml          # Add script entry point
```

## CLI Design

```bash
# Minimal
slo-window --target 99.9

# Full options
slo-window --target 99.9 --window 7d --format prometheus --service api-gateway
```

## Formatter Strategy

Each formatter is a pure function:
```python
def format_X(result: BurnRateResult, **kwargs) -> str
```

Dispatcher based on --format argument:
```python
FORMATTERS = {
    "human": format_human,
    "json": format_json,
    "prometheus": format_prometheus,
}
```

## Risks

| Risk | Mitigation |
|------|------------|
| Rich not installed | Graceful fallback to plain text |
| Invalid Prometheus YAML | Validate with pyyaml in tests |

## Definition of Done

- [ ] All PROMPT.md tasks completed
- [ ] All three formats work
- [ ] CLI is functional
- [ ] Tool is installable and runnable
- [ ] TASKS.md updated

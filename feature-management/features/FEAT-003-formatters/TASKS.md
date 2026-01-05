# FEAT-003: Task Tracking

## Status: New

## Progress

### Section 1: Human Formatter
- [x] Create `src/slo_window/formatters.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Module path exists and exposes formatter utilities
**Notes:** Added a dedicated module with shared helpers for the human formatter.

- [x] Implement `format_human()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Header, error budget summary, and aligned table shown for each alert window
**Notes:** Function builds plain text output by default and reuses helper string formatting.

- [x] Add optional rich support  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Rich tables render with color styling when the dependency is available
**Notes:** Gracefully falls back to plain text when rich is unavailable.

### Section 2: JSON Formatter
- [x] Implement `format_json()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Emit every field from `BurnRateResult` (config, error budget, windows)
- Provide derived threshold seconds to match example schema
**Notes:** Added `format_json` that flattens the result into a descriptive payload and pretty-prints via `json.dumps`.

- [x] Add unit test  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- JSON test suite validates structure and derived values
- Output stays pretty-printed for readability
**Notes:** Added `tests/test_formatters.py` that parses the formatter output, checks all keys, and ensures indentation is preserved.

### Section 3: Prometheus Formatter
- [x] Implement `format_prometheus()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Emit Prometheus groups/comments that reference the provided service
- Each alert window becomes a recording rule with the correct ratio and burn rate labels
**Notes:** Produced multi-rule YAML with inline explanations, ratio comparisons, and service-scoped labels.

- [x] Add unit test  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Rules exist for every configured window and include the stringified ratio from `BurnRateResult`
- Formatter rejects empty service names and surfaces the service label in each rule
**Notes:** Added pytest coverage that parses the output string to ensure alerts, ratios, and labels appear per window.

### Section 4: CLI Interface
- [x] Create `src/slo_window/cli.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- CLI module exists and drives formatter selection
**Notes:** Added a dedicated parser module that wires the calculator, formatters, and helpers into a cohesive interface.

- [x] Implement argument parsing  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Accepts documented arguments (`--target`, `--window`, `--budget`, `--format`, etc.) and validates window/budget values.
**Notes:** Parsed arguments include custom windows support and inline budget consumption validation with user-friendly errors.

- [x] Implement `main()`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Main constructs the SLO config, computes burn rates, and prints the selected formatter output.
**Notes:** `main()` now dispatches to human/json/prometheus formatters, enforces service requirements, and returns an exit code for scripting.

- [x] Create `__main__.py`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Allows `python -m slo_window` to delegate to the CLI entry point.
**Notes:** `__main__` imports `main()` and exits with its return code for entry-point compatibility.

### Section 5: Entry Point
- [x] Update `pyproject.toml`  COMPLETED - 2026-01-04
**Status:** DONE
**Acceptance Criteria:**
- Entry point script declared and UV knows to install it
- Builds can run once packaging metadata is available
**Notes:** Added `[build-system]` metadata plus `[tool.uv]` with `package = true` so future `uv sync`/`uv run slo-window` commands can install the console script when build dependencies are accessible.

- [ ] Test both invocation methods  FAILED - 2026-01-04
**Status:** BLOCKED
**Acceptance Criteria:**
- `python -m slo_window --target 99.9` executes correctly
- `slo-window --target 99.9` runs the console script
**Notes:** Verified `PYTHONPATH=src python -m slo_window --target 99.9` (plain table output) and `PYTHONPATH=src pytest tests/test_cli.py`. Recreated `.venv` to get a clean environment but `uv run slo-window --target 99.9` still fails (permissions when reading `~/.cache/uv/sdists-v9/.git` and hurt when the UV-managed Python cannot load `encodings`). Installing the package with `.venv/bin/python -m pip install -e .` also fails because pip cannot download `setuptools>=65.5.0` over the restricted network (`Failed to establish a new connection` / `No matching distribution found`). Without `setuptools`/`wheel`, UV/pip cannot materialize the console script, so the `slo-window` invocation remains blocked.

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

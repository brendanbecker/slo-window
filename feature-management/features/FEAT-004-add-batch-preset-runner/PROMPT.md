# FEAT-004: Add batch preset runner for slo-window combos

## Overview
Exploring different target-window-budget combinations requires repeatedly invoking `slo-window` with different flags. A batch runner that consumes a small preset definition would let demos and shared workflows reuse curated scenarios in a single command.

## Motivation
Sharing presets reduces friction for demos and collaborators who want to review specific SLO combos without scripting loops or remembering flag combinations.

## Requirements
- Support a presets definition provided via a file (YAML, JSON, etc.) or inline CLI syntax so that repositories can ship bundled scenarios.
- Iterate through each preset, invoking the existing computation pipeline, and emit formatter output into clearly delimited sections so both human tables and machine formats stay readable.
- Reuse the existing `compute_all` and formatter modules so that `--format human`, `--format json`, and `--format prometheus` behave identically as when running a single combo.
- Optionally provide a `--demo` flag that ships with built-in presets for common short/high and long/low combinations.

## Design
The CLI should parse the presets definition into a list of `{target, window, budget}` triples, then loop through them and call the current runner function for each triple. Delimiters should be printed between presets so downstream parsers can split the combined output when using machine formats. The new runner should expose the same `--format` flag and accept the existing `--service` flags for formats that require it.

## Tasks
### Section 1: Runner
- [ ] Parse a presets file or inline definition into a repeatable sequence of SLO arguments.
- [ ] Introduce a runner that iterates through presets, calls `compute_all`, and dispatches to the existing formatters without altering their implementations.
- [ ] Print delimiters between presets so multiple outputs remain readable in both human and machine formats.
- [ ] Optional: Add `--demo` to load built-in presets shipped with the CLI.

## Acceptance Criteria
- [ ] `slo-window --presets presets.yaml` iterates through each preset and prints human tables in sequence.
- [ ] The same presets definition works with `--format json` and `--format prometheus` (including required `--service`) without further changes.
- [ ] Unit tests cover parsing preset definitions and running the runner to produce results for each preset in order.

## Testing
- [ ] Add a presets file and run `slo-window --presets presets.yaml` to verify human tables are printed per preset without manual loops.
- [ ] Use the same presets file with `--format json` and `--format prometheus --service X` to ensure outputs still match expectations.
- [ ] Unit tests validate parsing and runner ordering.

## Dependencies
- None

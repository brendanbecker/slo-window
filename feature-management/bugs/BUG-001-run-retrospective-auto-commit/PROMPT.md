# BUG-001: run-retrospective tool doesn't commit changes

## Problem Statement
After automated runs, the `run-retrospective` MCP tool analyzes the session but does not commit the updated backlog/metadata when it completes. The workflow documentation says retrospectives should update summaries (e.g., feature counts) and auto-commit those changes, yet this run left the repo dirty (`feature-management/features/features.md`, `pyproject.toml`, etc.) while claiming the session finished.

## Steps to Reproduce
1. Run `scan_prioritize`, `process_bug` for FEAT-003, then `run_retrospective` as described in the OVERPROMPT workflow.
2. Observe that `run-retrospective` reports `_status: "RETROSPECTIVE_COMPLETE"` and `commit_status: null` but the working tree still has modifications (`git status`).
3. No commit is created automatically, so the workflow requires a manual commit before pushing.

## Error Details
```
run_retrospective returns _status: "RETROSPECTIVE_COMPLETE"
commit_status: null
```
The session reports success without capturing the metadata/backlog updates that were written to the repo.

## Environment
- Component: workflow
- Version: current

## Impact
Automated workflows leave the repo dirty and cannot be pushed without manual intervention, undermining the goal of end-to-end automation.

## Proposed Fix
Ensure `run-retrospective` runs `git add`/`git commit` (and optionally `git push`) before finishing, or at least signal that manual commit is required. Update the status metadata to flag whether a commit was created so operators know if they must check in changes.

## Acceptance Criteria
- [ ] `run-retrospective` commits the backlog/metadata changes it makes.
- [ ] Session output indicates whether the commit succeeded or if manual intervention is required.
- [ ] Automated OVERPROMPT runs end with a clean working tree.

## Testing
- [ ] Run a full OVERPROMPT session and confirm `git status` is clean after the retrospective.
- [ ] Add a regression test that covers automated commits when `run-retrospective` updates backlog files.

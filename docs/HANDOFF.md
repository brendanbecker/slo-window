# Handoff: Presentation Planning Session

## Context

You're helping plan a **Monday leadership presentation** for WIZARD - a DevOps automation project. The key narrative shift: **Phase 0 is complete** (or will be by Monday), so we're demonstrating capability, not just asking for trust.

## The Projects

### WIZARD
- **What**: DevOps automation - work items → skill matching → PR generation
- **Location**: `~/projects/tools/wizard/`
- **Status**: Pending leadership approval for Phase 1 (MVP)
- **Key docs**: `docs/BUILD_VS_BUY.md`, `docs/BUSINESS_CASE.md`, `docs/presentation/`

### agent-toolkit (Phase 0)
- **What**: Development Agent Toolkit - AI agents that can write, test, commit code
- **Location**: `~/projects/tools/agent-toolkit/`
- **Status**: Being built this weekend, expected complete by Monday
- **Components**: 5 agents (scan-prioritize, process-bug, run-tests, create-work-item, run-retrospective) + 12 SDK tools
- **Runs on**: OpenAI Agents SDK via Azure OpenAI (enterprise-approved)

### slo-window (Demo Project)
- **What**: CLI tool that calculates multi-window burn rate alert thresholds for SLO alerting
- **Location**: `~/projects/demos/slo-window/` (also pristine copy at `slo-window-pristine/`)
- **Status**: Stage 5 complete - features generated, ready for implementation
- **Features**: 3 features (error budget calc, burn rate compute, output formatters)
- **Purpose**: Demo vehicle to show agent-toolkit building real, useful software

## The Demo Plan

Record a demo showing:
1. **Codex** with agent-toolkit MCP server connected
2. **OVERPROMPT loop** - autonomous agent workflow
3. **slo-window** being built feature-by-feature by agents
4. Agents: scan-prioritize → process-bug → run-tests → commit

**Narrative**: "We built this SLO tool using the Phase 0 toolkit. Now imagine this applied to WIZARD's skills."

## The Presentation Shift

| Before | After |
|--------|-------|
| "Approve Phase 0 + Phase 1" | "Phase 0 is done. Approve Phase 1." |
| "Trust us to build the toolkit" | "Here's the toolkit. Watch it work." |
| Risk: Implementation capability gap | Risk: Mitigated - toolkit proven |
| Timeline: 3 weeks + MVP | Timeline: MVP only |

## Key Files to Reference

```
~/projects/tools/wizard/
├── docs/BUILD_VS_BUY.md          # Options analysis (includes Anthropic Enterprise)
├── docs/BUSINESS_CASE.md         # Value proposition, roadmap
├── docs/RISKS.md                 # Risk assessment
├── docs/IMPLEMENTATION_REALITY.md # Phase 0 breakdown
└── docs/presentation/
    ├── SLIDES_OUTLINE.md         # Current slide deck outline
    ├── TALKING_POINTS.md         # Speaker notes
    └── ONE_PAGER.md              # Executive summary

~/projects/demos/slo-window/
├── CLAUDE.md                     # Project context
├── docs/PROJECT_SUMMARY.md       # What slo-window does
├── docs/ARCHITECTURE.md          # Technical design
└── feature-management/features/  # The 3 features for agents to implement
```

## Session Goals

1. **Update presentation materials** to reflect Phase 0 completion
2. **Plan the demo recording** - what to show, how long, key moments
3. **Refine the narrative** - "Phase 0 proves the approach, now approve Phase 1"
4. **Consider demo logistics** - VHS for terminal recording? OBS? asciinema?

## Questions to Address

- How long should the demo be? (Recommendation: 2-3 minutes max)
- What's the key "wow moment"? (Agents autonomously implementing features?)
- Should demo be embedded in slides or shown live?
- Do we need a backup if live demo fails?

## Recording Options Discussed

- **VHS** (by Charm) - scripted terminal recordings as code
- **asciinema** - terminal recording with shareable player
- **OBS** - full screen recording
- **Descript** - edit video by editing transcript

---

*Handoff created: 2026-01-03*
*From: WIZARD documentation + slo-window setup session*

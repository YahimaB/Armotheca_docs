---
name: docs-development-phases
description: "Writes and maintains Armotheca production documents in Development_Phases/: the Development Roadmap, the weekly plan of each phase and the Implementation Status of the build. Use for scheduling, milestones, scope cuts, done criteria, phase acceptance, progress tracking, and recording what the build contains or where it differs from the docs."
---

# Development Phases documents

Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md).

## Documents

| File | Holds |
| --- | --- |
| `Development_Roadmap.md` | All phases: duration, focus, deliverables, milestones, the Networking-First Principle. Links each weekly plan. |
| `Phase_<N>_<Short_Name>.md` | The weekly plan of one phase, created from the [Phase_Plan](templates/Phase_Plan.md) template when that phase is planned in detail. |
| `Implementation_Status.md` | What the current build contains, and where the code and the build differ from the docs, with the reason. |

## Rules

- Link specs by section; never copy their rules or numbers into a plan. If a week needs a rule or class that no spec describes, write that spec first.
- Build and accept every feature as networked, per the roadmap's [Networking-First Principle](../../../Development_Phases/Development_Roadmap.md#networking-first-principle). Never schedule a separate "make it multiplayer" step.
- "Done when" items are verifiable outcomes ("a client sees the same letter queue after rejoining"), never tasks ("implement OrderManager").
- Mark go/no-go gates explicitly and say what happens on no-go.

## Workflow

1. Read the roadmap, the phase plan and every spec the change touches.
2. Edit the plan. Keep week numbers contiguous and the Overview table in sync.
3. When scope changes, update the roadmap and the phase plan together, and note what moved to which phase.

## Checks

- Each week has Required sources, Work this week and Done when, and Networking wherever it adds networked state.
- Roadmap and phase plan agree on duration, focus and deliverables.

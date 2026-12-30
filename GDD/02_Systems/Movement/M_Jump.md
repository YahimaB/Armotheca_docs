---
id: M_Jump
type: mechanic
system: Movement
status: Draft
---

# Jump

> **System:** [_Movement_System](_Movement_System.md) · **Technical:** [_Movement_Module › States](../../../Technical_Design/Movement/_Movement_Module.md#states)

## Summary

A single jump with a fixed height and forgiving timing, for the small ledges, gaps and obstacles of the realms.

## Rules

A jump is simple to judge and hard to miss.

- **One jump, one height.** There is no double jump, and holding the button does not make the jump higher.
- **Limited air control.** A player can correct a jump but not turn it around completely.
- **A jump keeps the speed it started with.** A jump out of a sprint flies at the sprint's speed; steering in the air never makes a character faster than a walk.
- **Coyote time.** A press shortly after walking off an edge still jumps.
- **Jump buffering.** A press shortly before landing jumps on landing.
- **A ceiling ends the rise.** A character that hits a ceiling drops back at once; it does not hang under it.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `Space` | South button | Press: jump |

## Tunable Parameters

Values: [Movement › Jump](../../06_Balancing/Movement.md#jump)

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- Do realms need any traversal beyond a single jump (ladders, grapples, climbable ledges)?

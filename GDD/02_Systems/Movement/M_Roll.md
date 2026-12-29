---
id: M_Roll
type: mechanic
system: Movement
status: Draft
---

# Roll

> **System:** [_Movement_System](_Movement_System.md) · **Technical:** [_Movement_Module › States](../../../Technical_Design/Movement/_Movement_Module.md#states)

## Summary

A quick burst in one direction: the way out of a tight spot.

## Rules

A roll is a commitment: it is fast, and once it has started the player only watches it end.

- **One press rolls** in the direction of the input, or the way the character faces when there is no input.
- **A roll goes its whole way.** It cannot be steered or cut short, and it ends at a walk in its direction.
- **Only from the ground.** What each movement state allows: [_Movement_System › Interactions](_Movement_System.md#interactions).
- **A short cooldown, counted from the end of a roll,** keeps rolls from being chained into a way of travelling faster than a sprint.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `Left Ctrl` | East button | Press: roll |

## Tunable Parameters

Values: [Movement › Roll](../../06_Balancing/Movement.md#roll)

## Feedback

Readable at a glance by teammates: a rolling character looks like one on every player's screen.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)

## Waits for Later Steps

- **The invulnerability window** at the start of a roll, which makes it the main defensive tool in combat: with Combat, the first system that deals damage. Its value returns to the balancing sheet with it.
- **A roll breaks a hold at a target:** with Interaction.

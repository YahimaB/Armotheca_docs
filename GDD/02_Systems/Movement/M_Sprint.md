---
id: M_Sprint
type: mechanic
system: Movement
status: Draft
---

# Sprint

> **System:** [_Movement_System](_Movement_System.md) · **Technical:** [_Movement_Module › States](../../../Technical_Design/Movement/_Movement_Module.md#states)

## Summary

A held modifier for a higher top speed.

## Rules

Sprinting costs nothing at this stage, so the workshop never feels sluggish.

- **Held, not switched on.** The character sprints while the button is held and it moves on the ground.
- **A higher top speed than walking, with the acceleration of walking.** So a turn at a sprint takes longer and swings wider than at a walk, which sells momentum.

What a sprint becomes in the air: [M_Jump](M_Jump.md#rules).

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `Left Shift` | Left stick press | Hold: sprint |

## Tunable Parameters

Values: [Movement › Sprint](../../06_Balancing/Movement.md#sprint)

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md); every feature with movement.

## Open Questions

- On a gamepad the sprint is a press of the left stick that has to be held, as it was built. The design also named a shoulder button. To be tried once bindings can be changed in the settings.

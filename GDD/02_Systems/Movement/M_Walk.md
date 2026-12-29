---
id: M_Walk
type: mechanic
system: Movement
status: Draft
---

# Walk

> **System:** [_Movement_System](_Movement_System.md) · **Technical:** [_Movement_Module › States](../../../Technical_Design/Movement/_Movement_Module.md#states)

## Summary

Default locomotion: the character goes where the stick or the keys point, as the camera sees it.

## Rules

Walking answers at once, because it is what a player does every second.

- **Directions are the camera's.** Up on the stick is away from the camera, whichever way the character faces.
- **The character turns to face where it goes,** quickly: there are no tank controls.
- **A stick pushed part of the way walks slower.** Speed follows the stick, from a slow step to the full walk speed.
- **Starting and stopping are short.** The character reaches its speed and comes to rest within a few frames.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `W` `A` `S` `D` | Left stick | Walk |

## Tunable Parameters

Values: [Movement › Walk](../../06_Balancing/Movement.md#walk)

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md); every feature with movement.

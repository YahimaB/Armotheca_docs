---
id: _Movement_System
type: system
status: Draft
---

# Movement System

> **Glossary:** [Movement](../../00_Overview/Glossary.md#movement) · **Balancing:** [Movement](../../06_Balancing/Movement.md) · **Technical:** [_Movement_Module](../../../Technical_Design/Movement/_Movement_Module.md)

## Overview

Movement is the one verb every player uses every second, in the workshop and in the realms alike. It must feel responsive and readable rather than realistic: a cluttered co-op workshop and a short, dangerous expedition both reward a character that starts, stops and turns instantly. The move set is deliberately small (walk, sprint, jump, roll), so players spend their attention on teammates, orders and monsters, not on the controller.

Design goals:

- **Snappy control:** the character responds within a frame or two; no long acceleration ramps or slippery stops.
- **Readable intent:** teammates can tell at a glance whether someone is walking, sprinting, airborne or rolling.
- **One move set everywhere:** the workshop and the realms have no rules of their own for moving.

References: **Overcooked / PlateUp!** (instant movement with a dash for crowded kitchens), **Moonlighter** (roll as the single defensive tool), **Hades** (crisp dash with brief invulnerability and a tight cooldown), **A Hat in Time** (forgiving jump with coyote time and buffering).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Walk](M_Walk.md) | Default analog locomotion with fast facing | Draft |
| [M_Sprint](M_Sprint.md) | Held modifier for higher top speed, no stamina | Draft |
| [M_Jump](M_Jump.md) | Single fixed-height jump with forgiving timing | Draft |
| [M_Roll](M_Roll.md) | Directional burst with a cooldown | Draft |

## Interactions

A character is in one movement state at a time, and the state decides which moves are open and whether the player can interact.

| State | The character | Can sprint | Can jump | Can roll | Can interact |
| --- | --- | --- | --- | --- | --- |
| Grounded | Stands or moves on the ground | Yes | Yes | Yes | Yes |
| Airborne | Jumps or falls | No ([M_Jump](M_Jump.md#rules)) | No | No | No |
| Rolling | Is in a roll | No | No | No | No |
| Rooted | Stands still while the player holds at a target ([M_Continuous_Interaction › Rooted](../Interaction/M_Continuous_Interaction.md#rooted)); it cannot walk | No | No | Yes: the roll ends the hold | It is the hold |

- **A character that walks off an edge** stays grounded for the coyote time and is airborne after it ([M_Jump](M_Jump.md#rules)).
- **A roll that leaves the ground** goes on to its end and falls meanwhile.

## Waits for Later Steps

What the design of movement holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **A downed player cannot move:** with Combat.
- **Whether the weapons attack in each state:** with Combat.

## Open Questions

- The camera that follows a player in the workshop has no mechanic doc: how far behind it stands, how it is turned and how fast. Its values are in [Movement › Camera](../../06_Balancing/Movement.md#camera) as built; [M_Walk](M_Walk.md#rules) only says that directions are the camera's.
- Should sprint and roll eventually draw from a stamina pool, or stay free to keep the workshop frantic but fluid?

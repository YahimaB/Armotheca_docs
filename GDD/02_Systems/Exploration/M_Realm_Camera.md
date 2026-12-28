---
id: M_Realm_Camera
type: mechanic
system: Exploration
status: Draft
---

# Realm Camera

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [_Movement_Module › Cameras](../../../Technical_Design/Movement/_Movement_Module.md#cameras)

## Summary

Inside a realm the camera looks steeply down on the player from high above, in a fixed direction, so the horde on every side is visible. The workshop keeps its third-person camera.

## Rules

1. **High and fixed.** In a realm the camera follows the local player from a high position at a steep angle. Its compass direction is set by the realm's layout and never changes; the player cannot turn, tilt, pan or zoom it.
2. **Realms only.** The workshop keeps the third-person camera behind the player. The camera changes during the passage through a Magic Door or the Exit Portal ([M_Door_Lifecycle](M_Door_Lifecycle.md)), never in open play.
3. **Movement follows the screen:** pushing up moves the character away from the camera.
4. **The player stays visible.** Anything that comes between the camera and the player, such as a tree crown, a rock arch or a wall, fades out around them.
5. **Sounds are heard from the character**, not from the camera above it.
6. **One camera per player.** Each player's camera follows only that player, so a team can split up across the realm.
7. **The horde arrives from off screen:** waves spawn outside what this camera shows ([M_Mob_Spawning](M_Mob_Spawning.md)).

## Player Input

None.

## Tunable Parameters

Values: [Exploration › Realm Camera](../../06_Balancing/Exploration.md#realm-camera)

## Edge Cases

- A downed player's camera stays on them until the revive or the bleed-out ([M_Health_And_Downed](../Combat/M_Health_And_Downed.md)).
- A void room is not a realm and keeps the workshop's camera.

## Dependencies

- [M_Door_Lifecycle](M_Door_Lifecycle.md): the passages where the camera changes.

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Should the camera pull back a little as Realm Pressure rises, to keep a growing horde in view?
- Do interaction prompts and the choice of the best target ([M_Targeting](../Interaction/M_Targeting.md)) need different values under this camera?
- Realm layouts and realm art were made for the third-person camera: which of them need a pass for the view from above?

---
id: M_Realm_Pressure
type: mechanic
system: Exploration
status: Draft
---

# Realm Pressure

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [Mob_AI](../../../Technical_Design/Exploration/Mob_AI.md)

## Summary

A danger level that rises while a realm is occupied — the force that replaces a door timer in ending expeditions.

## Rules

1. Pressure starts at level 0 when the realm is created and rises one level at a fixed interval while the realm is occupied.
2. It never resets during an expedition, including when members step out and back in.
3. Each level shortens the interval between waves, enlarges every wave and raises the number of mobs allowed alive at once, up to a performance cap ([M_Mob_Spawning](M_Mob_Spawning.md)).
4. From a set level, Elemental Beasts arrive with the waves in every band, so even the area near the Exit Portal stops being safe.
5. The level itself keeps rising; the wave interval, the wave size and the number of mobs stop at their caps.

## Tunable Parameters

Values: [Exploration › Realm Pressure](../../06_Balancing/Exploration.md#realm-pressure)

## Feedback

How players see and hear it: [UI_Realm_Pressure](../../05_UI/Hud/UI_Realm_Pressure.md).

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Should Realm Pressure also raise mob damage or health at high levels, or is more mobs enough to push teams home? The first pass in the arena says that weapons with four modifiers outkill the largest waves several times over ([Combat › First Pass in the Arena](../../06_Balancing/Combat.md#first-pass-in-the-arena)).

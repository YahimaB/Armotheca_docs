---
id: M_Assembly
type: mechanic
system: Crafting
status: Draft
---

# Assembly (2-Piece Modular)

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Category Resolution](../../../Technical_Design/Crafting/_Crafting_Module.md#category-resolution)

## Summary

A weapon is assembled on the bench from exactly one foundation and one payload, then locked with a mallet strike.

## Rules

| Category | Foundation Component | Payload Component |
|---|---|---|
| **Sword** | Hilt | Blade |
| **Wand (1-Handed)** | Short Shaft | Magical Core |
| **Staff (2-Handed)** | Long Shaft | Magical Core |

1. The **payload** (Blade or Core) defines the weapon's Base Damage. The Element comes from a treatment, not from the payload ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)).
2. The **foundation** (Hilt or Shaft) defines the weapon category and contributes to Quality. Its timber sets how long the weapon's treatments last ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)).
3. Any other pairing (e.g. Short Shaft + Blade) is incompatible and rejected by the bench; the last-inserted item returns to the player's backpack, or onto the floor if the backpack is full.
4. Flow on the [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md):
   1. A player snaps a processed payload (e.g. *Sun-Forged Blade*) into the Payload socket.
   2. A player snaps a foundation (e.g. *Ebony Hilt*) into the Foundation socket.
   3. Either player strikes the bench with the *Runed Mallet* (instant interaction), triggering a short locking animation.
   4. The finished weapon (*Sun-Forged Ebony Sword*) appears on the output riser showing Quality and Base Damage. It is ready for dispatch or to be equipped.

5. **Joined by hand.** A weapon is always assembled by a player: no helper and no station does it.
6. **The weapon carries the modifiers of both components** ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)), at most two from each. Two components that both carry a modifier of the same group are rejected like an incompatible pairing.
7. **The bench stands from the start** and needs no research.

## Player Input

Place / snap and strike: [M_Instant_Interaction](../Interaction/M_Instant_Interaction.md).

## Tunable Parameters

Values: [Crafting › Assembly](../../06_Balancing/Crafting.md#assembly)

## Feedback

Mallet strike, locking animation, output riser. Flawless weapons glow ([M_Quality](M_Quality.md)).

## UI

- [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md)

## Dependencies

- [M_Weapon_Naming](M_Weapon_Naming.md)
- [M_Weapon_Modifiers](M_Weapon_Modifiers.md): what the finished weapon can carry.
- Components: [E_Blade](../../03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../../03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../../03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../../03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../../03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md)

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Can an assembled weapon be disassembled to recover one component?

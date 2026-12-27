---
id: M_Quality
type: mechanic
system: Crafting
status: Draft
---

# Weapon Stats & Quality Tiers

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Weapon Stat Model](../../../Technical_Design/Crafting/_Crafting_Module.md#weapon-stat-model-locked)

## Summary

Every weapon has exactly two stats, Quality and Base Damage. Quality is grouped into named tiers that commissions and UI use.

## Rules

| Stat | Range | Source | Notes |
|---|---|---|---|
| **Quality** | 1–100 (integer) | Average of both components' Quality, rounded | Set during processing ([M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md)). |
| **Base Damage** | Constant per payload material | The metal of the Blade or the essence of the Core | Not modified by Quality or by the foundation at this stage. |

1. **Quality tiers** are named bands of the single Quality stat: **Crude**, **Standard**, **Masterwork**, **Flawless**. They are used by commissions and by the UI and add **no hidden stat bonuses**.
2. Typical use: Crude is accepted only by undemanding clients and rejected by the Academy; Standard is the default result of processing without mini-games; Masterwork is required by demanding clients; Flawless gets top payouts.
3. **Material attributes are not stats.** Each component carries a material identity (e.g. Ebony, Star-steel), used by commission criteria, naming and visuals ([_Item_List › Components](../../03_Entities/Items/_Item_List.md#components)). A material also sets one constant: the payload's metal or essence sets Base Damage, and the foundation's timber sets how long the weapon's treatments last ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)).
4. **Modifiers are not stats.** What a weapon does in a fight beyond its Base Damage comes from the modifiers it carries; each has a constant strength that Quality does not change ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)).

## Tunable Parameters

Values: [Crafting › Quality Tiers](../../06_Balancing/Crafting.md#quality-tiers), [Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage)

## Feedback

Flawless weapons emit a subtle particle glow.

## UI

- [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md), [UI_Letter_Commission_Board](../../05_UI/World/UI_Letter_Commission_Board.md): tier badges.

## Dependencies

- [M_Assembly](M_Assembly.md)

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md), [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Should the foundation ever contribute to Base Damage, or only to Quality?

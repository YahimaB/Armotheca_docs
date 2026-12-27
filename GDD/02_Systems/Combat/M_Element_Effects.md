---
id: M_Element_Effects
type: mechanic
system: Combat
status: Draft
---

# Element Effects

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Statuses](../../../Technical_Design/Combat/_Combat_Module.md#statuses)

## Summary

A weapon's On-hit Element modifier gives it an Element, and every hit of that weapon leaves the Element's status on the target.

## Rules

1. **A weapon gets its Element from a treatment, not from its material** ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). A weapon without an On-hit Element modifier has no Element and leaves no status.
2. **One status per Element.** Every hit of an automatic attack ([M_Auto_Attack](M_Auto_Attack.md)) leaves the status of the weapon's Element:

   | Element | Modifier and status | What it does | Tier |
   | --- | --- | --- | --- |
   | Fire | Burn | The target takes damage over time | III |
   | Arcane | Hex | The target takes more damage from every hit | IV |
   | Lightning | Shock | Stops the target for a moment. It cannot be shocked again until a short time has passed | V |
   | Holy | Quell | The target hits softer | VI |
   | Frost | Chill | The target moves slower | VII |
   | Physical | Sunder | Strips the target's armour, even below zero ([M_Hit_Rules](M_Hit_Rules.md)) | VIII |

3. **A status is a constant of its modifier, not a weapon stat.** Its strength is the same for every weapon that carries it; Quality and the weapon's materials do not change it. Where a status deals damage, that damage is a share of the weapon's own damage: its Base Damage with its Basic and Shape modifiers, before the size, the armour and the luck of the single hit ([M_Hit_Rules](M_Hit_Rules.md)). A second hit leaves the same status as the first.
4. **One status of a kind per target.** A new hit with the same Element renews the status instead of adding a second one.
5. **Different statuses work together** on the same target.
6. **On Apex Guardians** Chill and Shock have no effect, Quell works at half strength, and Burn, Hex and Sunder work in full. A Guardian can be weakened, but never held in place.
7. **The horde can be hardened against an Element or weak to it** ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)). Apart from the forecast, mobs have no resistances or weaknesses, and a beast does not resist its own Element: the forecast is the one place to look.
8. **The Element fades with its treatment** ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)).

Impact, Chain and Burst were Element effects until 2026-12-27; they are On-hit Actions now ([M_Attack_Modifiers](M_Attack_Modifiers.md)).

## Tunable Parameters

Values: [Combat › Weapon Modifiers](../../06_Balancing/Combat.md#weapon-modifiers)

## Feedback

Each status shows on the target in the colour of its Element ([Colour and Light §3](../../../Art_Direction/00_Basics/Colour_and_Light.md#3-element-colours)).

## Dependencies

- [M_Auto_Attack](M_Auto_Attack.md): the hits that carry the status.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): how a weapon gets and loses its Element.
- [M_Quality](../Crafting/M_Quality.md): Base Damage.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Should a Quality tier strengthen the status? It would give Quality a meaning in combat.

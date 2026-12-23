---
id: E_Frost_Wyrm
type: entity
category: Mobs
status: Draft
---

# Frost Wyrm

> **Roster:** [_Mob_Roster](../../_Mob_Roster.md) · **Technical:** [Mob_AI](../../../../../Technical_Design/Exploration/Mob_AI.md)

## Description & Role

Apex Guardian of [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md), in its Apex Arena. Guards the **Glacial Heart**.

## Behaviour & States

| Phase | Attacks | Calls for help |
| --- | --- | --- |
| First | **Tail Sweep** (ring), **Frost Breath** (line) | No |
| Second | **Tail Sweep**, **Icicles** (circles), **Frost Breath** | A Frost Wraith |
| Third | **Tail Sweep**, **Frost Breath**, **Hail** (volley) | Frost Wraiths |

What ring, circles, line and volley mean: [_Mob_Roster › Apex Guardians](../../_Mob_Roster.md#apex-guardians).

## Stats

Values: [Combat › Mobs](../../../../06_Balancing/Combat.md#mobs), [Combat › Apex Guardians](../../../../06_Balancing/Combat.md#apex-guardians).

## Outputs

Drops the [Glacial Heart](../../../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) on defeat.

## UI

Name and health bar: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Art & Audio References

- Look: [L04_Mobs › Frost Wyrm](../../../../../Art_Direction/02_Locations/L04_Frostbite_Cavern/L04_Mobs.md#frost-wyrm).

## Appears In

- [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) (Apex Arena)
- [F06_Uber_Weapon](../../../../01_Features/F06_Uber_Weapon.md)

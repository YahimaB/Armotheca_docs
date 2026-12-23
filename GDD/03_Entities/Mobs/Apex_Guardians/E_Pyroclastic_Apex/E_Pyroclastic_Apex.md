---
id: E_Pyroclastic_Apex
type: entity
category: Mobs
status: Draft
---

# Pyroclastic Apex

> **Roster:** [_Mob_Roster](../../_Mob_Roster.md) · **Technical:** [Mob_AI](../../../../../Technical_Design/Exploration/Mob_AI.md)

## Description & Role

Apex Guardian of [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md), in its Apex Arena. Guards the **Ignis Core**.

## Behaviour & States

| Phase | Attacks | Calls for help |
| --- | --- | --- |
| First | **Fire Breath** (line), **Embers** (volley) | No |
| Second | **Meteors** (circles), **Fire Breath**, **Embers** | A Fire Salamander |
| Third | **Eruption** (ring), **Fire Breath**, **Embers** | Fire Salamanders |

What ring, circles, line and volley mean: [_Mob_Roster › Apex Guardians](../../_Mob_Roster.md#apex-guardians).

## Stats

Values: [Combat › Mobs](../../../../06_Balancing/Combat.md#mobs), [Combat › Apex Guardians](../../../../06_Balancing/Combat.md#apex-guardians).

## Outputs

Drops the [Ignis Core](../../../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) on defeat.

## UI

Name and health bar: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Art & Audio References

- Look: [L02_Mobs › Pyroclastic Apex](../../../../../Art_Direction/02_Locations/L02_Pyroclastic_Trench/L02_Mobs.md#pyroclastic-apex).

## Appears In

- [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) (Apex Arena)
- [F06_Uber_Weapon](../../../../01_Features/F06_Uber_Weapon.md)

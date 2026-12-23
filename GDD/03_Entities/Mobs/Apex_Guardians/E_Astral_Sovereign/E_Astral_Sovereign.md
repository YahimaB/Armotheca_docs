---
id: E_Astral_Sovereign
type: entity
category: Mobs
status: Draft
---

# Astral Sovereign

> **Roster:** [_Mob_Roster](../../_Mob_Roster.md) · **Technical:** [Mob_AI](../../../../../Technical_Design/Exploration/Mob_AI.md)

## Description & Role

Apex Guardian of [L03_Astral_Quarry](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md), in its Apex Arena. Guards the **Astral Prism**.

## Behaviour & States

| Phase | Attacks | Calls for help |
| --- | --- | --- |
| First | **Star Volley** (volley), **Rift** (line) | No |
| Second | **Starfall** (circles), **Star Volley**, **Rift** | Void Slimes |
| Third | **Collapse** (ring), **Star Volley**, **Rift** | Void Slimes |

What ring, circles, line and volley mean: [_Mob_Roster › Apex Guardians](../../_Mob_Roster.md#apex-guardians).

## Stats

Values: [Combat › Mobs](../../../../06_Balancing/Combat.md#mobs), [Combat › Apex Guardians](../../../../06_Balancing/Combat.md#apex-guardians).

## Outputs

Drops the [Astral Prism](../../../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) on defeat.

## UI

Name and health bar: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Art & Audio References

- Look: [L03_Mobs › Astral Sovereign](../../../../../Art_Direction/02_Locations/L03_Astral_Quarry/L03_Mobs.md#astral-sovereign).

## Appears In

- [L03_Astral_Quarry](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) (Apex Arena)
- [F06_Uber_Weapon](../../../../01_Features/F06_Uber_Weapon.md)

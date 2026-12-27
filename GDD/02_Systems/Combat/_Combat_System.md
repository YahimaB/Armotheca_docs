---
id: _Combat_System
type: system
status: Draft
---

# Combat System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Combat](../../06_Balancing/Combat.md) · **Technical:** [_Combat_Module](../../../Technical_Design/Combat/_Combat_Module.md)

## Overview

In a realm the weapons in a player's two weapon slots attack by themselves: the sword swings, the wand or staff fires orbs. The player fights by moving, rolling and choosing which weapons to bring and how to treat them. Damage per hit is the weapon's Base Damage ([M_Quality](../Crafting/M_Quality.md)); everything else a hit does comes from the modifiers the weapon carries ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). There are no hidden numbers and no levelling inside a realm. Purpose, experience goals and references are in [F04_Combat](../../01_Features/F04_Combat.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Auto_Attack](M_Auto_Attack.md) | Every weapon in a weapon slot attacks by itself in a realm | Draft |
| [M_Sword_Swing](M_Sword_Swing.md) | Melee arc at the nearest enemy in reach | Draft |
| [M_Magic_Orb](M_Magic_Orb.md) | Single-target projectile for wands and staves | Draft |
| [M_Attack_Modifiers](M_Attack_Modifiers.md) | Basic, Shape and On-hit Action modifiers change the attack | Draft |
| [M_Element_Effects](M_Element_Effects.md) | The weapon's Element leaves a status on every target it hits | Draft |
| [M_Health_And_Downed](M_Health_And_Downed.md) | Player health, invulnerability, downed, revive, bleed-out | Draft |

## Interactions

- **The weapons are the build.** A player grows stronger in a realm only through the weapons in the slots: their family, their Base Damage and their modifiers. Nothing is gained and lost inside an expedition.
- **Space is the danger.** Minor Fauna hurt by touch, so a player surrounded by the horde takes damage; Elemental Beasts and Apex Guardians attack with a warning ([_Mob_Roster › Shared Rules](../../03_Entities/Mobs/_Mob_Roster.md#shared-rules)).
- **Roll is the defence.** The invulnerability window of [M_Roll](../Movement/M_Roll.md) carries a player through the horde and answers telegraphed attacks.
- **Quality has no effect in combat.** Modifiers do: [M_Attack_Modifiers](M_Attack_Modifiers.md), [M_Element_Effects](M_Element_Effects.md).
- **The horde answers the build.** Each door forecasts which treatments its horde is hardened against and weak to ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)).
- **Wand and staff share the orb attack**; their difference is handedness and visuals ([E_Wand](../../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../03_Entities/Items/Weapons/E_Staff/E_Staff.md)).
- **Starter weapon:** every player starts with a Crude Iron Bog Oak Sword in a slot, so nobody enters a realm unarmed.
- **Friendly fire:** off.
- **Workshop safety:** no combat happens inside the workshop, and no weapon attacks there.
- Mob health, damage, drops and stagger rules: [_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md). How the horde arrives: [M_Mob_Spawning](../Exploration/M_Mob_Spawning.md).

## Shared State

- **Health and downed state** (owned by [M_Health_And_Downed](M_Health_And_Downed.md)): blocks movement and interactions while downed.

## UI

- Health and downed display: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Open Questions

- Should wands and staves diverge (e.g. staff orb pierces or is larger) once the weapon stat lock is lifted?
- Should Quality ever influence combat, or remain purely commercial?
- Should the starter sword be impossible to sell?

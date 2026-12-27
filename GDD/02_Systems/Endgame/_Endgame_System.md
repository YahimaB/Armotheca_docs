---
id: _Endgame_System
type: system
status: Draft
---

# Endgame System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Endgame](../../06_Balancing/Endgame.md) · **Technical:** [_Endgame_Module](../../../Technical_Design/Endgame/_Endgame_Module.md)

## Overview

The campaign ends when the team forges the Uber-Weapon from the four Primordial Catalysts. Purpose, experience goals and the post-campaign payoff are in [F06_Uber_Weapon](../../01_Features/F06_Uber_Weapon.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Forging_Ritual](M_Forging_Ritual.md) | The 4-phase synchronised forging ritual | Draft |
| [M_Prestige](M_Prestige.md) | Endless mode after the campaign: rank, stronger enemies, chaos modifiers | Draft |

## Interactions

Catalysts come from Apex Guardians ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)) and are shown on a pedestal in the workshop ([E_Primordial_Catalyst](../../03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md)). What gates the ritual, now that the workshop tiers are cut, is not decided ([M_Research](../Progression/M_Research.md#what-the-workshop-tiers-gated)); it repeats the kinds of work of the processing stations ([_Processing_System](../Processing/_Processing_System.md)) at higher intensity, on its own stations in the Crucible Hall ([L00_Workshop](../../04_Locations/L00_Workshop/L00_Workshop.md)). Completing it starts or raises [M_Prestige](M_Prestige.md).

## Shared State

- **Collected catalysts** and **ritual phase** (owned by [M_Forging_Ritual](M_Forging_Ritual.md)).
- **Prestige rank** (owned by M_Prestige): read by realms, mobs and letters.

## UI

- Ritual phase display and victory screen: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

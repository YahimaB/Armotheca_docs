---
id: _Progression_System
type: system
status: Draft
---

# Progression System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Progression](../../06_Balancing/Progression.md) · **Technical:** [_Progression_Module](../../../Technical_Design/Progression/_Progression_Module.md)

## Overview

Currencies earned from commissions buy workshop tiers, which unlock stations, clients and the right to buy Magic Doors. Purpose and experience goals are in [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Currencies](M_Currencies.md) | Gold, reputation, Emergency Tokens, blueprints and catalysts | Draft |
| [M_Workshop_Tiers](M_Workshop_Tiers.md) | Three tiers with upgrade requirements and unlocks | Draft |

## Interactions

A tier makes doors **available**; each door is then bought separately with gold ([M_Door_Purchase](../Exploration/M_Door_Purchase.md)). The top tier gates the Uber-Weapon ([M_Forging_Ritual](../Endgame/M_Forging_Ritual.md)) and the Apex Arenas ([_World_Map](../../04_Locations/_World_Map.md)).

## Shared State

- **Treasury and reputation** (owned by [M_Currencies](M_Currencies.md)): shared by the team.
- **Current tier** (owned by [M_Workshop_Tiers](M_Workshop_Tiers.md)): read by doors, stations and letter generation.

## UI

- Upgrade ledger: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc). The "upgrade affordable" hint is planned.

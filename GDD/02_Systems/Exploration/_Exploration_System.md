---
id: _Exploration_System
type: system
status: Draft
---

# Exploration System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Exploration](../../06_Balancing/Exploration.md) · **Technical:** [_Exploration_Module](../../../Technical_Design/Exploration/_Exploration_Module.md)

## Overview

Doors are bought, opened into a freshly rolled realm, and kept open for entering only briefly; inside there is no time limit. A realm is seen from high above and is never quiet: hordes arrive in waves around the players while they harvest, nodes are placed per opening, harvesting depletes the realm, and Realm Pressure makes every wave larger. Purpose and experience goals are in [F03_Expeditions](../../01_Features/F03_Expeditions.md); the realms are in [_World_Map](../../04_Locations/_World_Map.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Door_Purchase](M_Door_Purchase.md) | Doors go on sale by tier of the technology tree and are bought with gold | Draft |
| [M_Door_Lifecycle](M_Door_Lifecycle.md) | Ready → entry window → in progress → cooldown; leaving a realm | Draft |
| [M_Realm_Instancing](M_Realm_Instancing.md) | Realm lifetime and per-opening variation | Draft |
| [M_Harvesting](M_Harvesting.md) | Striking nodes, yields and depletion | Draft |
| [M_Node_Spawning](M_Node_Spawning.md) | Node placement per opening | Draft |
| [M_Mob_Spawning](M_Mob_Spawning.md) | Horde waves around the players, beast zones, ambushers | Draft |
| [M_Realm_Pressure](M_Realm_Pressure.md) | Danger that rises while a realm is occupied | Draft |
| [M_Realm_Camera](M_Realm_Camera.md) | High fixed camera inside realms | Draft |
| [M_Horde_Forecast](M_Horde_Forecast.md) | A door shows which treatments its horde is hardened against and weak to | Draft |
| [M_Harvest_Rigs](M_Harvest_Rigs.md) | Planted rigs send raws home until the horde overruns them | Draft |

## Interactions

### What pushes players home

There is no expedition timer. Instead:

1. **Letter deadlines** keep ticking in the workshop ([M_Letter_Flow](../Orders/M_Letter_Flow.md)).
2. **Backpack capacity** fills up ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)).
3. **Realm Pressure** rises the longer the realm is occupied, and the hordes grow with it ([M_Realm_Pressure](M_Realm_Pressure.md), [M_Mob_Spawning](M_Mob_Spawning.md)).
4. **Depletion:** harvested nodes do not regrow, so a realm gradually runs out of easy resources ([M_Harvesting](M_Harvesting.md)).

### What changes from one expedition to the next

The forecast of a door turns ([M_Horde_Forecast](M_Horde_Forecast.md)) at the pace the treatments on the team's weapons fade ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)), so the same realm asks for different weapons over time. A planted rig ([M_Harvest_Rigs](M_Harvest_Rigs.md)) gives the team a place to defend instead of a route to run.

How players avoid waiting for each other: [Core_Loop › Pacing](../../00_Overview/Core_Loop.md#pacing--anti-downtime).

## Shared State

- **Expedition membership** (owned by [M_Door_Lifecycle](M_Door_Lifecycle.md)).
- **Realm instance** with its nodes, mobs and dropped cargo (owned by [M_Realm_Instancing](M_Realm_Instancing.md)).
- **Pressure level** (owned by M_Realm_Pressure), read by mob spawning.
- **Active letters** (owned by M_Letter_Flow), read by node and mob spawning guarantees.
- **Forecast of each door** (owned by [M_Horde_Forecast](M_Horde_Forecast.md)), read by combat.

## UI

- [UI_Realm_Pressure](../../05_UI/Hud/UI_Realm_Pressure.md)

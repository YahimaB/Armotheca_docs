---
id: _Transport_System
type: system
status: Draft
---

# Transport System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Transport](../../06_Balancing/Transport.md) · **Technical:** [_Transport_Module](../../../Technical_Design/Transport/_Transport_Module.md)

## Overview

The team hands work over to helpers: an imp works a station in place of a player, and pixies and nixies send materials from one place to the next. So a chain runs by itself from a raw to a component. Hands make quality and helpers make quantity ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)).

Design goals:

- **A helper takes over work that a player knows by heart.** Nothing has to be automated, and every step can be taken back by hand at any time.
- **Where things stand matters more than before.** Lines are straight, have a reach and get in each other's way, so the floor is the puzzle.
- **A line that stands still says so,** and goes on by itself when its reason is gone.

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Helpers](M_Helpers.md) | The three helpers: making and merging them, their tiers, setting them onto stations and storages and taking them off | Draft |
| [M_Material_Transport](M_Material_Transport.md) | The lines of pixies and nixies: where one can go, and what is sent along it and when | Draft |

## Interactions

Helpers are made at a station and sit on stations and storages ([M_Helpers](M_Helpers.md)). What an imp does at its station is told with the jobs it does ([M_Material_Processing › Imps](../Processing/M_Material_Processing.md#imps)). Lines run over the building floor, and what stands there is in their way ([M_Station_Building](../Building/M_Station_Building.md)). What they bring follows the filters of every inventory ([M_Inventory](../Inventory/M_Inventory.md)), and the clock of a material decides when it may be sent ([M_Item_Conditions](../Inventory/M_Item_Conditions.md)).

```mermaid
flowchart LR
    Spirit[Spirit Stand] -->|makes and merges| Helpers[M_Helpers]
    Helpers -->|an imp| Station[A station that wants hands]
    Helpers -->|a pixie or a nixie| Perch[A perch of a station or a storage]
    Perch -->|one line each| Target[A station or a storage]
    Station -->|its products| Perch
```

## Shared State

- **Which helper sits where** (owned by [M_Helpers](M_Helpers.md)), read by the stations and by the lines.
- **The lines and what is on its way** (owned by [M_Material_Transport](M_Material_Transport.md)).

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md), [UI_Lines](../../05_UI/World/UI_Lines.md)

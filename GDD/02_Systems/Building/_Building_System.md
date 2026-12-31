---
id: _Building_System
type: system
status: Draft
---

# Building System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Building](../../06_Balancing/Building.md) · **Technical:** [_Building_Module](../../../Technical_Design/Building/_Building_Module.md)

## Overview

The team decides which stations and storages stand in its workshop, how many of each, and where. The floor is a puzzle of its own: what lies far apart costs steps, and what lies close together can be in the way or in danger.

Design goals:

- **Trying a layout costs nothing but time.** Moving is free, and taking down gives everything back.
- **A layout never locks anybody out.** Whatever stands can be reached.
- **Building never stops the work.** What is moved goes on working until it stands in its new place.

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Station_Building](M_Station_Building.md) | Choosing, paying, placing, moving and taking down stations and storages on a grid, and what stands dangerously beside what | Draft |

## Interactions

What a station does once it stands is told in [_Processing_System](../Processing/_Processing_System.md), what a storage does in [M_Material_Storage](../Inventory/M_Material_Storage.md). Building is paid with raws and with the gold that letters bring in ([M_Currencies](../Progression/M_Currencies.md)), and which stations stand decides what letters ask for ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md#only-what-the-team-can-make)). So letters pay for the stations that bring better letters.

## Shared State

- **What stands where** (owned by [M_Station_Building](M_Station_Building.md)), read by Orders as the stations the team has.
- **The gold of the team** (owned by [M_Currencies](../Progression/M_Currencies.md)), which a building takes from.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Placement_Preview](../../05_UI/World/UI_Placement_Preview.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md)

---
id: _Processing_System
type: system
status: Draft
---

# Processing System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Processing](../../06_Balancing/Processing.md) · **Technical:** [_Processing_Module](../../../Technical_Design/Processing/_Processing_Module.md)

## Overview

Raw materials from expeditions cannot go straight onto a weapon. They pass through chains of stations, and each tier of the technology tree brings a new state or condition of matter that has to be moved, kept and kept alive along the chain. Hands make quality and helpers make quantity ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)): a station worked by a player can give more than Standard, a station worked without one cannot. Stations use the common interaction model: loading and unloading are instant interactions, working a station is a continuous interaction ([_Interaction_System](../Interaction/_Interaction_System.md)). Purpose and experience goals are in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md).

References for the chains: *Factorio* and *Satisfactory* (old products feed new ones, every tier a new logistics problem), *Alchemy Factory* (a fantasy factory whose stations are read at a glance).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Resource_Processing](M_Resource_Processing.md) | Four kinds of station, recipes, leftovers and helpers | Draft |
| [M_Material_States](M_Material_States.md) | Eight states and fourteen conditions of a material | Draft |
| [M_Material_Transport](M_Material_Transport.md) | How each state gets from one station to the next: hands, imps, vessels, links and stores | Draft |
| [M_Operations](M_Operations.md) | Every operation a station can do, used or not yet | Draft |
| [M_Processing_Mini_Game](M_Processing_Mini_Game.md) | Optional timing that sets Quality | Draft |
| [M_Station_Building](M_Station_Building.md) | Building researched stations and arranging them on a grid | Draft |

## Interactions

[M_Research](../Progression/M_Research.md) unlocks a station. [M_Resource_Processing](M_Resource_Processing.md) says what the station makes from what; [M_Material_States](M_Material_States.md) says what state its inputs and outputs are in and how long their conditions last; [M_Material_Transport](M_Material_Transport.md) says how each state is carried to the next station. [M_Processing_Mini_Game](M_Processing_Mini_Game.md) sets Quality where a player works the station by hand. The materials feed [M_Assembly](../Crafting/M_Assembly.md) and [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).

## Shared State

- **Component Quality** (set by M_Processing_Mini_Game, read by [M_Quality](../Crafting/M_Quality.md)).
- **State and conditions of every material** (owned by [M_Material_States](M_Material_States.md)), read by the stations that take it.
- **Where every unit is** (owned by [M_Material_Transport](M_Material_Transport.md)): in a station, a vessel, a link or a store.
- **Researched stations** (owned by [M_Research](../Progression/M_Research.md)), read by the building menu.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Station_Output](../../05_UI/Screens/UI_Station_Output.md). Mini-game displays: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

---
id: _Processing_System
type: system
status: Draft
---

# Processing System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Processing](../../06_Balancing/Processing.md) · **Technical:** [_Processing_Module](../../../Technical_Design/Processing/_Processing_Module.md)

## Overview

Raw materials from expeditions cannot go straight onto a weapon; they need physical labour and careful refinement. **All processing is done by hand.** What factories may take over later: [Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints). Each station involves direct handling, multi-step procedures and optional timing mini-games that set the resulting component's Quality. Stations use the common interaction model: loading and unloading are instant interactions, working a station is a continuous interaction ([_Interaction_System](../Interaction/_Interaction_System.md)). Purpose and experience goals are in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Resource_Processing](M_Resource_Processing.md) | Station pipelines from raw material to component | Draft |
| [M_Processing_Mini_Game](M_Processing_Mini_Game.md) | Optional timing that sets Quality | Draft |
| [M_Station_Building](M_Station_Building.md) | What each station is for and would cost to build | Draft |

## Interactions

[M_Resource_Processing](M_Resource_Processing.md) turns raw materials into blades, foundations and cores, and [M_Processing_Mini_Game](M_Processing_Mini_Game.md) sets their Quality at one station of each pipeline. The components feed [M_Assembly](../Crafting/M_Assembly.md).

## Shared State

- **Component Quality** (set by M_Processing_Mini_Game, read by [M_Quality](../Crafting/M_Quality.md)).

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md). Mini-game displays: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

---
id: UI_Station_Output
type: ui
category: Screens
status: Draft
---

# Station Output

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Station Output](../../../Technical_Design/UI/_UI_Module.md#station-output)

## Purpose

Lets a player choose what a station makes. Opens at a station that can make more than one thing; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Station | Title | Its name | [_Prop_List](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree) |
| Products | List of Rows; at a component station in two groups, "Makes" and "Works into a component" | Name and what goes in, with the number of units | [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md), [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Set | The row of the current product has a gold frame |
| Not researched | The row is missing |
| The station works | No row can be chosen until the job is done |
| Something lies on the station | Every row can be chosen. A row whose work does not take what lies there says that those units will come out beside the station ([M_Material_Processing › A Change of Work](../../02_Systems/Processing/M_Material_Processing.md#a-change-of-work)) |

## Input & Navigation

The options button at a station that can make more than one thing opens it, whatever lies on the station and whatever the backpack holds ([M_Targeting › Options](../../02_Systems/Interaction/M_Targeting.md#options)). One press on a row sets the station and closes the screen.

## Used By

- [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md), [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md)

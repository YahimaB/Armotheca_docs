---
id: UI_Building_Menu
type: ui
category: Screens
status: Draft
---

# Building Menu

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Building Menu](../../../Technical_Design/UI/_UI_Module.md#building-menu)

## Purpose

Shows the stations the team could build and what each one is for. Opens with its key; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Stations | Scrollable list on the left, one Row per station | Name | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Name | Title on the right | The selected station | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Description | Label | What the station is for | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Accepts | List of Labels | The materials and parts it takes | [M_Resource_Processing](../../02_Systems/Processing/M_Resource_Processing.md) |
| Cost | Label | Gold and raw resources; what the team lacks is in red | [Processing › Station Building](../../06_Balancing/Processing.md#station-building) |
| Build | Button | Dark, with "Coming later" | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Opened | The first station is selected |
| Enough gold and materials | The cost in the normal colour |
| Not enough | The missing part of the cost in red |

## Input & Navigation

The building key opens and closes it, as do Close, Escape and the gamepad's Start button. Up and down move through the list; the selection shows its station on the right.

## Used By

- [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md)

## Open Questions

- Station pictures: wait for the UI style and the station models.

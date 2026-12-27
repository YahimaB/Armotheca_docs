---
id: UI_Building_Menu
type: ui
category: Screens
status: Draft
---

# Building Menu

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Building Menu](../../../Technical_Design/UI/_UI_Module.md#building-menu)

## Purpose

Shows the stations the team can build, what each one is for and what it costs. Opens with its key; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Stations | Scrollable list on the left, one Row per station, under a heading per tier. Links and stores follow the station that brings their state | Name, and how many stand already | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Name | Title on the right | The selected station | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Description | Label | What the station is for | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Makes | Label | What it makes; not shown for a store | [M_Resource_Processing](../../02_Systems/Processing/M_Resource_Processing.md) |
| Cost | Label | Raw resources; what the team lacks is in red | [Processing › Station Building](../../06_Balancing/Processing.md#station-building) |
| Build | Button | Closes the menu and puts the station into the player's hands as a preview on the grid | [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Opened | The first station is selected |
| Enough materials | The cost in the normal colour |
| Not enough | The missing part of the cost in red, the Build button dark, the reason beside it |
| Not researched | The row is dark and names its tier; the Build button is dark |
| Not on a building floor | The Build button is dark: "Stand in the hall or in a void room" |

## Input & Navigation

The building key opens and closes it, as do Close, Escape and the gamepad's Start button. Up and down move through the list; the selection shows its station on the right.

## Used By

- [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md)

## Open Questions

- Station pictures: wait for the UI style and the station models.

---
id: UI_Hud_Hints
type: ui
category: Hud
status: Draft
---

# HUD Hints

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › HUD Hints](../../../Technical_Design/UI/_UI_Module.md#hud-hints)

## Purpose

Reminds players in the top right corner, left of the treasury, which keys open the backpack and the building menu.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Backpack hint | Icon and Badge | A backpack and its key | The current binding of the action |
| Building hint | Icon and Badge | A hammer and its key | The current binding of the action |

## States

The keys follow remapping and switch to gamepad buttons while a gamepad is used, like the controls hint.

## Input & Navigation

Display only.

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md), [M_Station_Building](../../02_Systems/Processing/M_Station_Building.md)

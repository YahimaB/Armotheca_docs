---
id: UI_Hud_Hints
type: ui
category: Hud
status: Draft
---

# HUD Hints

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › HUD Hints](../../../Technical_Design/UI/_UI_Module.md#hud-hints)

## Purpose

Reminds players in the top right corner, left of the treasury ([UI_Treasury](UI_Treasury.md)), which buttons open the backpack and the building menu, and which ones belong to building while they build.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Backpack_Hint` | Label | The button and what it opens: `[I] Backpack` | The current button of the action ([UI_Controls](../Screens/UI_Controls.md)) |
| `Building_Hint` | Label | `[B] Build`. While the player rearranges or sets helpers: `[B] Done`. While they place something: `[R] Turn` and `[B] Stop` | The same; [M_Station_Building › Player Input](../../02_Systems/Building/M_Station_Building.md#player-input), [M_Helpers › Player Input](../../02_Systems/Transport/M_Helpers.md#player-input) |

## States

- **Button names** are those the player chose, for the device they used last, as in the [interaction prompt](UI_Interaction_Prompt.md).

## Input & Navigation

Display only.

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md), [M_Station_Building](../../02_Systems/Building/M_Station_Building.md), [M_Helpers](../../02_Systems/Transport/M_Helpers.md)

---
id: UI_Hud_Hints
type: ui
category: Hud
status: Draft
---

# HUD Hints

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › HUD Hints](../../../Technical_Design/UI/_UI_Module.md#hud-hints)

## Purpose

Reminds players in the top right corner which button opens the backpack.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Backpack_Hint` | Label | The button and what it opens: `[I] Backpack` | The current button of the action ([UI_Controls](../Screens/UI_Controls.md)) |

## States

- **Button names** are those the player chose, for the device they used last, as in the [interaction prompt](UI_Interaction_Prompt.md).

## Input & Navigation

Display only.

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md)

## Waits for Later Steps

- **The hint of the building menu:** with Processing.
- **Its place left of the treasury:** with the treasury, in Market.

---
id: UI_Backpack
type: ui
category: Screens
status: Draft
---

# Backpack

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Backpack](../../../Technical_Design/UI/_UI_Module.md#backpack)

## Purpose

Shows everything a player carries, and lets them choose the weapons they fight with and drop items. Opens with its key; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Weapon slots | Two Slots, on the left | As [UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md) | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md) |
| Backpack | Grid of Slots on the right, six columns and four rows | One item per slot in its colour, with its name; a vessel with what it holds; how long is left where a clock runs | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| Details | Label under the grid | Name and details of the selected item | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Empty slot | Dim |
| Full backpack | All slots filled; walking over loose drops no longer collects them |

## Input & Navigation

The backpack key opens and closes it, as do Close, Escape and the gamepad's Start button. Pointing at or selecting a slot shows its item under the grid.

- **Choosing a weapon in the grid** puts it into its weapon slot. A weapon that was there takes its place in the grid.
- **Choosing a filled weapon slot** puts its weapon into a free backpack slot.
- **The drop action on a backpack slot** drops its item onto the floor in front of the player.

Rules: [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md).

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md)

## Open Questions

- Item icons: wait for the UI style.
- Dragging items between slots, and splitting stacks once items stack.
- A flash when an item goes in or out.
- Which key and which gamepad button drop an item?

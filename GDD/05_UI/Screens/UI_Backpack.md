---
id: UI_Backpack
type: ui
category: Screens
status: Draft
---

# Backpack

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Backpack](../../../Technical_Design/UI/_UI_Module.md#backpack)

## Purpose

Shows everything a player carries and lets them put items in and take them out. Opens with its key; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Weapon slots | Four Slots in a rhombus, on the left | As [UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md) | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Hands | Slot under the rhombus | What the hands hold | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Backpack | Grid of Slots on the right, six columns and four rows | One item per slot in its colour, with its name | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Details | Label under the grid | Name and details of the selected item | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Empty slot | Dim |
| Full backpack | All slots filled; walking over loose drops no longer collects them |

## Input & Navigation

The backpack key opens and closes it, as do Close, Escape and the gamepad's Start button. Choosing a slot swaps the hands with it; a weapon slot ignores what it does not take. Pointing at or selecting a slot shows its item under the grid.

## Used By

- [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md)

## Open Questions

- Item icons: wait for the UI style.
- Dragging items between slots, and splitting stacks once items stack.
- A sign on the slots that cannot take what the hands hold, and a flash when an item goes in or out.

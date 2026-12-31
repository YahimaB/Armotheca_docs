---
id: UI_Storage
type: ui
category: Screens
status: Draft
---

# Storage

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Storage](../../../Technical_Design/UI/_UI_Module.md#storage); the moves: [_Interaction_Module › Storages](../../../Technical_Design/Interaction/_Interaction_Module.md#storages)

## Purpose

Shows a storage beside the player's backpack, so that a player can take any stack of it and give any stack the storage accepts ([M_Material_Storage › The Window](../../02_Systems/Inventory/M_Material_Storage.md#the-window)). It opens with the options button at a storage; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Storage_Panel` | Panel, on the left, with one `Storage_Slot` for each slot of the storage, in rows of four | The name of the storage, and the stack in each slot as in [UI_Backpack](UI_Backpack.md#elements) | [M_Material_Storage › What a Storage Holds](../../02_Systems/Inventory/M_Material_Storage.md#what-a-storage-holds) |
| `Backpack_Panel` | Panel, on the right, with one `Backpack_Slot` for each slot of the backpack, in rows of four | "Backpack", and the stack in each slot | [M_Inventory_Player › The Backpack](../../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| `Details_Value` | Value, under the panels | The stack of the selected slot, as in [UI_Backpack](UI_Backpack.md#elements) | [M_Item](../../02_Systems/Inventory/M_Item.md), [M_Item_Conditions](../../02_Systems/Inventory/M_Item_Conditions.md) |
| `Move_Hint` | Text, under the details | What the two buttons do with the selected stack, and how many units it would be: `[Click] Take ×12`, `[Right click, F] Take ×1`. Only the first where no more than one unit can move, and the reason where none can | The selected stack, and the room on the other side |
| `Close_Button` | Button | Back to the game | |

## States

- **Empty slot:** dimmed, without a name.
- **A stack that cannot move is dimmed too,** though its name stays: the storage does not take it, or the side it would go to has no room. While it is selected, `Move_Hint` says which: `Backpack full`, `Full` for the storage, `Not kept here`.
- **Selected slot:** marked, one at a time in both panels together. It stays selected when its stack is gone.
- **Everything that changes shows at once,** whoever changed it: another player who takes or gives, a unit that sets, a stack that is gone.

## Input & Navigation

- **The options button** at a storage opens it, on the first filled slot of the storage, or on its first slot if it is empty.
- **Selecting:** the pointer selects the slot it moves over, unlike in the backpack, where a selected stack has to survive the way to a button. With the keyboard and the gamepad, moving to a slot selects it, and they go from one panel to the other.
- **Moving the whole stack:** a click, or the submit button (`Enter`, South button).
- **Moving one unit:** a right click, or the options button.
- **Closing:** the back button and `Close_Button`. The window also closes by itself when the storage is gone or out of reach.

## Used By

- [M_Material_Storage](../../02_Systems/Inventory/M_Material_Storage.md)
- [UI_Station_Window](UI_Station_Window.md), which is the same window with a station in place of the storage.

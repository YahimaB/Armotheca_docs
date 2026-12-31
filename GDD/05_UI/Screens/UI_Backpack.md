---
id: UI_Backpack
type: ui
category: Screens
status: Draft
---

# Backpack

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Backpack](../../../Technical_Design/UI/_UI_Module.md#backpack); the slots: [_Inventory_Module › Player Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)

## Purpose

Shows everything a player has, and lets them choose the weapons they keep ready and drop items. It opens with its key; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Backpack" | |
| `Weapons_Panel` | Panel, on the left, with one `Weapon_Slot` for each weapon slot | The kind each slot takes and the name of the weapon in it, as on the HUD ([UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md)) | [M_Inventory_Player › Weapon Slots](../../02_Systems/Inventory/M_Inventory_Player.md#weapon-slots) |
| `Backpack_Panel` | Panel, on the right, with one `Backpack_Slot` for each slot of the backpack, in rows of four | The stack in each slot: the name of its item, and the number of its units where there is more than one | [M_Inventory_Player › The Backpack](../../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| `Details_Value` | Value, under the grid | The stack of the selected slot: its name, how many units of its stack size it holds, and for a material its state, what it sits in, its conditions, and what its clock does next and in how many seconds. For a component and a weapon its Quality with the tier, the Base Damage it has or gives, and its modifiers ([UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md)) | [M_Item](../../02_Systems/Inventory/M_Item.md), [M_Item_Conditions](../../02_Systems/Inventory/M_Item_Conditions.md), [M_Quality](../../02_Systems/Crafting/M_Quality.md) |
| `Drop_Button` | Button | Drops one unit of the selected backpack slot | [M_Inventory_Player › Dropping](../../02_Systems/Inventory/M_Inventory_Player.md#dropping) |
| `Close_Button` | Button | Back to the game | |

## States

- **Empty slot:** dimmed, without a name.
- **Selected slot:** marked, one at a time, for every device. `Details_Value` and the drop act on it. It stays selected while the pointer or the keyboard is on one of the buttons.
- **Nothing to drop:** `Drop_Button` cannot be pressed while the selected slot is empty or is a weapon slot.
- **A stack that changes while the screen is open** shows at once: a unit that sets, a stack that is gone.

## Input & Navigation

- The backpack button ([M_Inventory_Player › Player Input](../../02_Systems/Inventory/M_Inventory_Player.md#player-input)) opens it while no other screen is open, and closes it again. `Close_Button` and the back button close it too.
- **Selecting:** a click selects a slot, and the pointer passing over one does not. With the keyboard and the gamepad, moving to a slot selects it. They start on the first slot of the backpack and move from slot to slot, and between the two panels.
- **Choosing:** a click on the slot that is already selected, or the submit button. So a weapon can be selected with the mouse and dropped, without putting it into its slot.
- **Choosing a weapon in the backpack** puts it into its weapon slot. A weapon that was there takes its place in the backpack.
- **Choosing a filled weapon slot** puts its weapon into the backpack.
- **The drop button:** a tap drops one unit of the selected backpack slot, holding it drops the whole stack. What separates the two is the tap time of [Interaction › Targeting](../../06_Balancing/Interaction.md#targeting).

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md)

## Waits for Later Steps

- **Item icons:** with the art style of the interface.

## Open Questions

- Dragging a stack from slot to slot, and splitting a stack inside the backpack.
- A flash when an item goes in or out.

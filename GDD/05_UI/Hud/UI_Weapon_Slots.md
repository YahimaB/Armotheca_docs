---
id: UI_Weapon_Slots
type: ui
category: Hud
status: Draft
---

# Weapon Slots

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Weapon Slots](../../../Technical_Design/UI/_UI_Module.md#weapon-slots); the slots: [_Inventory_Module › Player Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)

## Purpose

Shows the two weapon slots in the lower left corner, so a player knows which weapons they keep ready.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Weapon_Slot_01`, `Weapon_Slot_02` | Two Slots side by side: the sword on the left, the wand or staff on the right | The name of the weapon in the slot | [M_Inventory_Player › Weapon Slots](../../02_Systems/Inventory/M_Inventory_Player.md#weapon-slots) |
| `Modifiers_Value` | Value in each slot | The names of the modifiers the weapon carries | [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) |
| `Kind_Label` | Label in each slot | The kind the slot takes: "Sword" on the left, "Wand or Staff" on the right | [M_Inventory_Player › Weapon Slots](../../02_Systems/Inventory/M_Inventory_Player.md#weapon-slots) |

## States

- **Empty:** a dimmed slot with the kind it takes.
- **Filled:** the weapon's name under the kind, and under it the names of its modifiers.

## Input & Navigation

Display only. Weapons are put into the slots in the [UI_Backpack](../Screens/UI_Backpack.md), which shows the same two slots.

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md), [UI_Backpack](../Screens/UI_Backpack.md)

## Waits for Later Steps

- **The time to a weapon's next attack,** and the flash at each attack in a realm: with Combat.
- **Weapon icons:** with the art style of the interface.

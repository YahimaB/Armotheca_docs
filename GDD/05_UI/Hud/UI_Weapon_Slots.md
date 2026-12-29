---
id: UI_Weapon_Slots
type: ui
category: Hud
status: Draft
---

# Weapon Slots

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Weapon Slots](../../../Technical_Design/UI/_UI_Module.md#weapon-slots)

## Purpose

Shows the two weapon slots in the lower left corner, so a player knows which weapons they fight with and, in a realm, when each one attacks.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Slots | Two Slots side by side: the sword on the left, the wand or staff on the right | The weapon in each slot in the colour of its material, or the empty slot | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md) |
| Kind | Label in each empty slot | "Sword" on the left, "Wand" on the right | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md) |
| Modifiers | Small text over each filled slot, in the words of [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) | Names of the two treatments and their pips | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Interval | Bar under each filled slot, in a realm only | The time to the weapon's next attack | [M_Auto_Attack](../../02_Systems/Combat/M_Auto_Attack.md) |

## States

| State | Look |
| --- | --- |
| Empty | Dim slot with the kind it takes |
| Filled | The weapon's colour and name |
| Attacking | In a realm: the fill runs and the slot flashes at each attack |

## Input & Navigation

Display only. Weapons are put into the slots in the [UI_Backpack](../Screens/UI_Backpack.md).

## Used By

- [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md), [M_Auto_Attack](../../02_Systems/Combat/M_Auto_Attack.md), [UI_Backpack](../Screens/UI_Backpack.md) (the same slots)

## Open Questions

- Weapon icons: wait for the UI style.

---
id: UI_Weapon_Slots
type: ui
category: Hud
status: Draft
---

# Weapon Slots

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Weapon Slots](../../../Technical_Design/UI/_UI_Module.md#weapon-slots)

## Purpose

Shows the two weapon slots and their keys in the lower left corner, so a player knows what each key draws and, in a realm, which weapons are attacking.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Slots | Two Slots side by side: 1 the sword, 2 the wand or staff | The weapon in each slot in the colour of its material, or the empty slot | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Kind | Label in each empty slot | "Sword" for 1, "Wand" for 2 | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Key | Badge on each slot | Its key, 1 or 2 | — |
| Modifiers | Small text over each filled slot, in the words of [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) | Names of the two treatments and their pips | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Interval | Bar under each filled slot, in a realm only | The time to the weapon's next attack | [M_Auto_Attack](../../02_Systems/Combat/M_Auto_Attack.md) |

## States

| State | Look |
| --- | --- |
| Empty | Dim slot with the kind it takes |
| Filled | The weapon's colour and name |
| Attacking | In a realm: the fill runs and the slot flashes at each attack |
| Drawn | The slot is empty and its frame lit: the weapon is in the hands |

## Input & Navigation

Display only. Keys 1 and 2 swap the hands with a slot ([M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md)).

## Used By

- [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md), [M_Auto_Attack](../../02_Systems/Combat/M_Auto_Attack.md), [UI_Backpack](../Screens/UI_Backpack.md) (the same slots)

## Open Questions

- Weapon icons: wait for the UI style.

---
id: UI_Weapon_Slots
type: ui
category: Hud
status: Draft
---

# Weapon Slots

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Weapon Slots](../../../Technical_Design/UI/_UI_Module.md#weapon-slots)

## Purpose

Shows the four weapon slots and their keys in the lower left corner, so a player knows what each key draws.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Slots | Four Slots in a rhombus: 1 top, 2 left, 3 right, 4 bottom | The weapon in each slot in the colour of its material, or the empty slot | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Kind | Label in each empty slot | "Sword" for 1 and 2, "Wand" for 3 and 4 | [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md) |
| Key | Badge on each slot | Its key, 1–4 | — |

## States

| State | Look |
| --- | --- |
| Empty | Dim slot with the kind it takes |
| Filled | The weapon's colour and name |
| Drawn | The slot is empty and its frame lit: the weapon is in the hands |

## Input & Navigation

Display only. Keys 1–4 swap the hands with a slot ([M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md)).

## Used By

- [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md), [UI_Backpack](../Screens/UI_Backpack.md) (the same rhombus)

## Open Questions

- Weapon icons: wait for the UI style.

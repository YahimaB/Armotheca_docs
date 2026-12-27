---
id: UI_Weapon_Modifiers
type: ui
category: Widgets
status: Draft
---

# Weapon Modifiers

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Weapon Modifiers](../../../Technical_Design/UI/_UI_Module.md#weapon-modifiers)

## Purpose

Shows what a weapon or a component carries, wherever its details are shown: in the backpack, over the assembly bench, on the Weapon Rack and in the prompt of a weapon that lies around.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Groups | Row of four Slots: Basic, Shape, Element, Action. A component shows two Slots | The name of the modifier in each group; the Element in its colour | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Life | Pips under Element and Action | One pip per expedition the treatment still lasts; used ones are hollow | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Effect | Label, only in the details of the backpack | One line for what the modifier does | [M_Attack_Modifiers](../../02_Systems/Combat/M_Attack_Modifiers.md), [M_Element_Effects](../../02_Systems/Combat/M_Element_Effects.md) |

## States

| State | Look |
| --- | --- |
| Empty group | A dim outline with the first letter of the group |
| Last expedition | The last pip blinks slowly |
| Used up | All pips hollow, the name struck through: it goes with the next expedition |

## Input & Navigation

Display only.

## Used By

- [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md), [UI_Backpack](../Screens/UI_Backpack.md), [UI_Assembly_Bench](../World/UI_Assembly_Bench.md), [UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md) (names and pips only)

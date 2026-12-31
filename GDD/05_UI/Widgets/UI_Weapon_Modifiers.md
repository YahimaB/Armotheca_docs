---
id: UI_Weapon_Modifiers
type: ui
category: Widgets
status: Draft
---

# Weapon Modifiers

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Names of Units](../../../Technical_Design/UI/_UI_Module.md#names-of-units)

## Purpose

Says which modifiers a weapon or a component carries, wherever its details are shown ([M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Modifiers | One line of the details | Every modifier with its group, in the order Basic, Shape, Element, Action: `Heavy (Basic), Burn (Element)` | [M_Weapon_Modifiers › Groups](../../02_Systems/Crafting/M_Weapon_Modifiers.md#groups) |
| Life | One more line, for a weapon with a treatment and for a loose Hilt or shaft | How many expeditions treatments last on it: `Treatments last 4 expeditions` | [M_Weapon_Modifiers › Treatments](../../02_Systems/Crafting/M_Weapon_Modifiers.md#treatments) |

## States

- **Nothing carried:** no line of modifiers.
- **Over a weapon slot of the HUD** only the names stand, without groups and without life ([UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md)).

## Input & Navigation

Display only.

## Used By

- [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md), [UI_Backpack](../Screens/UI_Backpack.md), [UI_Storage](../Screens/UI_Storage.md), [UI_Assembly_Bench](../Screens/UI_Assembly_Bench.md), [UI_Weapon_Slots](../Hud/UI_Weapon_Slots.md)

## Waits for Later Steps

- **How much life a treatment has left,** as pips that go out one by one: with Exploration.
- **What each modifier does,** in one line: with Combat.
- **A slot for each group,** with the Element in its colour: with the art style of the interface.

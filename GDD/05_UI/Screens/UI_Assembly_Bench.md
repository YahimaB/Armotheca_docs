---
id: UI_Assembly_Bench
type: ui
category: Screens
status: Draft
---

# Assembly Bench

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Assembly Bench](../../../Technical_Design/UI/_UI_Module.md#station-window)

## Purpose

Shows the parts on the assembly bench beside the player's backpack, and the weapon they would make ([M_Assembly](../../02_Systems/Crafting/M_Assembly.md)). A player uses it to choose which Blade goes in, and to take a part back. The weapon itself is hammered together at the bench, not in here. It is the window of every station that has one ([UI_Station_Window](UI_Station_Window.md)); this doc says what is special at the bench.

## Elements

As in [UI_Station_Window › Elements](UI_Station_Window.md#elements), with these differences:

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Station_Panel` | Panel, on the left, with two `Station_Slot` | The part in each slot, and over it what the slot is for: "Foundation", "Payload" | [M_Assembly › What the Bench Takes](../../02_Systems/Crafting/M_Assembly.md#what-the-bench-takes) |
| `Preview_Value` | Value, under the two slots | The weapon that the two parts would make: its name, its Quality with the tier, its Base Damage and its modifiers. Nothing while a part is missing | [M_Quality](../../02_Systems/Crafting/M_Quality.md), [M_Weapon_Naming](../../02_Systems/Crafting/M_Weapon_Naming.md), [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) |

## States

- **What the bench does not take is dimmed** in the backpack: everything that is no component, and with a part on the bench every component that makes no weapon with it. 
- **A slot that is taken** takes no second part: the first has to be taken out. `Move_Hint` says `Full`.

## Input & Navigation

As in [UI_Station_Window › Input & Navigation](UI_Station_Window.md#input--navigation), but the options button opens it at once. A component is always one unit, so there is only one button for moving it.

## Used By

- [M_Assembly](../../02_Systems/Crafting/M_Assembly.md), [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md)

## Waits for Later Steps

- **The bench as a thing of light:** runes that light up between two parts that fit, and the weapon as a hologram above them. With the art.

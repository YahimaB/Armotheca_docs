---
id: UI_Station_Window
type: ui
category: Screens
status: Draft
---

# Station Window

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Station Window](../../../Technical_Design/UI/_UI_Module.md#station-window)

## Purpose

Shows what lies in the input of a station beside the player's backpack, at the stations where it matters which piece goes in: the three that make components, and the assembly bench. A player uses it to pick the very Blade or sword that gets a modifier, and to take a piece back. The work itself is done at the station, not in here. It is the window of a storage ([UI_Storage](UI_Storage.md)) with the station in the place of the storage; the game goes on behind it. What is special at the bench: [UI_Assembly_Bench](UI_Assembly_Bench.md).

## Elements

As in [UI_Storage › Elements](UI_Storage.md#elements), with these differences:

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Station_Panel` | Panel, on the left, with one `Station_Slot` for each slot of the input | The name of the station, and the stack in each slot. While the station works modifiers in, over the slots what they are for: "Part or weapon", "Modifier material", "Second material" | [M_Material_Processing › What a Station Holds](../../02_Systems/Processing/M_Material_Processing.md#what-a-station-holds), [M_Weapon_Modifiers › Working One In](../../02_Systems/Crafting/M_Weapon_Modifiers.md#working-one-in) |
| `Preview_Value` | Value, under the slots | While the station works modifiers in, and all units it needs lie there: the component or weapon as it will be, with its name, Quality and modifiers, or why the modifier does not go in. Nothing with any other work | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md), [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) |

## States

- **What the station does not take now is dimmed** in the backpack. That depends on the work it is set to, and the window sets no other: a player chooses the work in the list first ([UI_Options](UI_Options.md)). While such a stack is selected, `Move_Hint` says `Does not fit here`.
- **What lies in the input can be taken back,** also while a job runs: the units of that job are used up already and are not shown.
- **Everything that changes shows at once,** whoever changed it. If another player sets the station to another work, the window stays open and follows.

## Input & Navigation

- **It opens** with `Open` in the list of options, at the bench with the options button itself.
- **Everything else** is as in [UI_Storage › Input & Navigation](UI_Storage.md#input--navigation). The product is not in the window: a press at the station takes it.

## Used By

- [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md), [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md)

---
id: UI_Assembly_Bench
type: ui
category: Screens
status: Draft
---

# Assembly Bench

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Assembly Bench](../../../Technical_Design/UI/_UI_Module.md#assembly-bench)

## Purpose

Shows the parts on the assembly bench beside the player's backpack, and the weapon they would make ([M_Assembly](../../02_Systems/Crafting/M_Assembly.md)). A player uses it to choose which Blade goes in, and to take a part back. The weapon itself is hammered together at the bench, not in here. It is the window of a storage ([UI_Storage](UI_Storage.md)) with the bench in the place of the storage; the game goes on behind it.

## Elements

As in [UI_Storage › Elements](UI_Storage.md#elements), with these differences:

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Bench_Panel` | Panel, on the left, with two `Bench_Slot` | "Assembly Bench"; the part in each slot, and over it what the slot is for: "Foundation", "Payload" | [M_Assembly › What the Bench Takes](../../02_Systems/Crafting/M_Assembly.md#what-the-bench-takes) |
| `Preview_Value` | Value, under the two slots | The weapon that the two parts would make: its name, its Quality with the tier, its Base Damage and its modifiers. Nothing while a part is missing | [M_Quality](../../02_Systems/Crafting/M_Quality.md), [M_Weapon_Naming](../../02_Systems/Crafting/M_Weapon_Naming.md), [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) |

## States

- **What the bench does not take is dimmed** in the backpack: everything that is no component, and with a part on the bench every component that makes no weapon with it. While one is selected, `Move_Hint` says `Does not fit here`.
- **A slot that is taken** takes no second part: the first has to be taken out. `Move_Hint` says `Full`.
- **Everything that changes shows at once,** whoever changed it.

## Input & Navigation

As in [UI_Storage › Input & Navigation](UI_Storage.md#input--navigation). A component is always one unit, so there is only one button for moving it. The finished weapon is not in the window: a press at the bench takes it.

## Used By

- [M_Assembly](../../02_Systems/Crafting/M_Assembly.md), [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md)

## Waits for Later Steps

- **The bench as a thing of light:** runes that light up between two parts that fit, and the weapon as a hologram above them. With the art.

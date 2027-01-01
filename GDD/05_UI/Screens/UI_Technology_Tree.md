---
id: UI_Technology_Tree
type: ui
category: Screens
status: Draft
---

# Technology Tree

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Technology Tree](../../../Technical_Design/UI/_UI_Module.md#technology-tree)

## Purpose

Shows what the team can research, lets a player choose what comes next, and takes the weapons that pay for it ([M_Research](../../02_Systems/Progression/M_Research.md)). It opens with a press at the lectern of the Armoury; the game goes on behind it.

## Mockup

```
+--------------------------------------------------------------------------------------+
| Technology Tree                                          The team researches: Pierce |
+--------------------------------+---------------------------+--------------------------+
| I   Fire and Iron      reached | Pierce (Action, ★)        | Backpack                 |
| [Kiln ✓] [Forge ✓] [Anvil ✓]  |                           | [    ][    ][    ][    ] |
| [Heavy ✓] [★ Pierce 1/2] [Long]| A modifier, worked in at  | [    ][    ][    ][    ] |
| II  Hide and Glue         open | the station that makes    |                          |
| [Extractor] [Drawing Eye] ...  | the component             | Ironwood Iron Sword      |
| [Swift] [Impact] [★ Forked]    | Made from Forged Head     | Quality 60, Standard     |
| III Crucible and Powder        |                           |                          |
| needs Swift, Impact or Forked  | 1 of 2 points             | Worth 1 point            |
| [Crucible] [Casting Bed] ...   | Paid with any sword       |                          |
|                                | [Chosen]                  | [Give]                   |
+--------------------------------+---------------------------+--------------------------+
| Given: Ironwood Iron Sword, 1 point                                          [Close] |
+--------------------------------------------------------------------------------------+
```

Values in the mockup are illustrative.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Chosen_Value` | Value, in the header | What the team researches now, or that nothing is chosen | [M_Research › Choosing](../../02_Systems/Progression/M_Research.md#choosing) |
| `Tree_Panel` | Panel, on the left, with one `Tier_Widget` for each tier that is in the game | The tree | [M_Research › The Tree](../../02_Systems/Progression/M_Research.md#the-tree) |
| `Tier_Widget` | Widget | The number and the name of the tier; whether it is open, reached or complete, or what opens it; its `Research_Widget`s, first the stations, then the new works, then the modifiers | [M_Research › Tiers](../../02_Systems/Progression/M_Research.md#tiers) |
| `Research_Widget` | Widget | The name, a star (`*`) for a modifier that has one, and how far it is: `Done`, else the points that are paid if there are any: `1/2`. The chosen one has a mark of its own | [M_Research](../../02_Systems/Progression/M_Research.md) |
| `Research_Panel` | Panel, in the middle | The selected research: what it is, what a station makes and what it does, or what a modifier is made from; the points paid and needed; which weapons count; where it cannot be chosen, why; and the weapons that were given for it, each with the player who gave it: `Ironwood Iron Sword, from Mira` | [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations), [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md#the-modifiers), [Progression › Research](../../06_Balancing/Progression.md#research) |
| `Choose_Button` | Button, under it | Makes the selected research the one the team works for: `[F] Choose`. On the chosen one: `Chosen` | [M_Research › Choosing](../../02_Systems/Progression/M_Research.md#choosing) |
| `Backpack_Panel` | Panel, on the right, with one `Backpack_Slot` for each slot of the backpack | The stack in each slot, as in [UI_Backpack](UI_Backpack.md#elements). What is no weapon is dimmed | [M_Inventory_Player › The Backpack](../../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| `Details_Value` | Value, under the slots | The selected weapon, as in [UI_Backpack](UI_Backpack.md#elements) | [M_Quality](../../02_Systems/Crafting/M_Quality.md) |
| `Worth_Value` | Value, under it | What the selected weapon is worth for the chosen research, or why it does not count: `Crude work counts for nothing`, `It needs Swift, Impact or Forked` | [M_Research › Pattern Weapons](../../02_Systems/Progression/M_Research.md#pattern-weapons) |
| `Give_Button` | Button | Gives the selected weapon for the chosen research | [M_Research › Giving a Weapon](../../02_Systems/Progression/M_Research.md#giving-a-weapon) |
| `Result_Value` | Value, at the bottom | What became of the weapon this player gave last. Empty when the window opens | |
| `Close_Button` | Button | Back to the game | |

## States

- **A research that cannot be chosen yet** is dark, and the middle says what it waits for.
- **Selected research and selected slot:** each marked, one at a time.
- **`Choose_Button` is off** for what is done, chosen already or cannot be chosen.
- **`Give_Button` is off** while nothing is chosen, no weapon is selected or the selected one does not count.

## Input & Navigation

- **It opens** on the chosen research, or on the first one that can be chosen. The first weapon is the selected slot.
- **Selecting:** a click, or moving there with the keyboard or the gamepad.
- **Choosing:** `Choose_Button`, or the options button (`F`, North button), from anywhere in the window. The submit button on a research goes on to `Choose_Button`.
- **Giving:** `Give_Button`, and nothing else. The submit button on a weapon goes on to it.
- **Closing:** the back button and `Close_Button`. The window also closes by itself when the lectern is out of reach.

## Used By

- [M_Research](../../02_Systems/Progression/M_Research.md), [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Waits for Later Steps

- **A tree that scrolls:** with the first tier for which the panel has no room.
- **Icons of stations and modifiers,** and the light and the chime when a research is done: with the art. On `master` they exist as vector drawings.

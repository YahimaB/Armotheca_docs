---
id: UI_Options
type: ui
category: Screens
status: Draft
---

# Options

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Options](../../../Technical_Design/UI/_UI_Module.md#options)

## Purpose

Lists everything the options button can do at a target that has several options. It is the same list at every target; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the target | [M_Targeting › The Target](../../02_Systems/Interaction/M_Targeting.md#the-target) |
| `Options_List` | List of Rows | One row for each option, in the words of the prompt: `Take a stack ×8`, `Make Flux` | The target |
| `Details_Value` | Value in a row | At a work of a station what goes in, with the number of units: `2 Iron Ingot + Charcoal`. For `Work in a modifier` not every material is named: `Blade / Sword + a modifier's material`. At a helper in the helpers mode where its line leads: `to Rack`, or `to Rack, stopped: Crosses another line`, so that two equal helpers can be told apart | [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials) |
| `Close_Button` | Button | Back to the game | — |

## States

- **The work a station is set to** has a row as well, which says `Makes` where the others say `Make`, and `Works in` where they say `Work in`. Choosing it changes nothing.
- **The list is always what can be done now.** While it is open, a row goes when its option goes, and a new one comes.
- **Nothing left:** the list closes when no option is left, and when the target is gone or out of reach.

## Input & Navigation

- **The options button** opens it at a target with several options. The first row is selected.
- **A press on a row** does the option and closes the list.
- **The options button once more** does the selected row ([M_Targeting › Several Options](../../02_Systems/Interaction/M_Targeting.md#several-options)).
- **The back button** closes it and does nothing.

## Used By

- [M_Targeting](../../02_Systems/Interaction/M_Targeting.md), [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md), [M_Helpers](../../02_Systems/Transport/M_Helpers.md)

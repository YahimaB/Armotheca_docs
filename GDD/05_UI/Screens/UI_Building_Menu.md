---
id: UI_Building_Menu
type: ui
category: Screens
status: Draft
---

# Building Menu

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Building Menu](../../../Technical_Design/UI/_UI_Module.md#building-menu)

## Purpose

Shows the stations and storages the team can build, what each one is for and what it costs, and leads to rearranging what stands and to setting helpers. It opens with its button; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Build" | |
| `Pieces_Panel` | Panel, on the left, with one `Piece_Widget` for each station of the tiers that are in the game and then for each storage | The name, and how many stand already: `×2`, or nothing | [M_Station_Building › What Can Be Built](../../02_Systems/Building/M_Station_Building.md#what-can-be-built) |
| `Piece_Panel` | Panel, on the right, with its own `Title` and the values below | The selected station or storage | |
| `Info_Value` | Value | What a station does, or what a storage takes | [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations), [M_Material_Storage › The Five Storages](../../02_Systems/Inventory/M_Material_Storage.md#the-five-storages) |
| `Makes_Value` | Value | What a station makes, in the words of its marker: `Makes Turned Shaft, Hilt`, `Works in a modifier`. Hidden for a storage | [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations) |
| `Price_Value` | Value | A line for each raw and one for the gold, each with what the team has: `4 Iron Ore (have 2)`. "Free" for a storage | [Building › Price and Size](../../06_Balancing/Building.md#price-and-size) |
| `Build_Button` | Button | Closes the menu; the preview appears in front of the player ([UI_Placement_Preview](../World/UI_Placement_Preview.md)) | |
| `Rearrange_Button` | Button | Closes the menu and begins rearranging | [M_Station_Building › Rearranging](../../02_Systems/Building/M_Station_Building.md#rearranging) |
| `Helpers_Button` | Button | Closes the menu and begins the helpers mode | [M_Helpers › The Helpers Mode](../../02_Systems/Transport/M_Helpers.md#the-helpers-mode) |
| `Close_Button` | Button | Back to the game | |

## States

- **Not researched yet:** the row is dark, `Build_Button` cannot be pressed, and the price says which research is missing: `Research the Drawing Eye first`. What belongs to a tier that is not in the game is not listed.
- **Opened:** the station that was selected last, or the first one.
- **Something is missing:** its line of the price is in the colour for bad news, and `Build_Button` cannot be pressed. It can be again as soon as the team has it.

## Input & Navigation

- **The building button** opens the menu. The back button and `Close_Button` close it, and on the keyboard the building button too. On a gamepad it does not: the D-pad moves through the menu.
- **Selecting:** a click, or moving to a row with the keyboard or the gamepad. The submit button on a row goes on to `Build_Button`.

## Used By

- [M_Station_Building](../../02_Systems/Building/M_Station_Building.md), [M_Helpers](../../02_Systems/Transport/M_Helpers.md)

## Waits for Later Steps

- **A list that scrolls:** with the first station for which the panel has no room.
- **Pictures of the stations:** with the art style of the interface.

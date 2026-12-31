---
id: UI_Placement_Preview
type: ui
category: World
status: Draft
---

# Placement Preview

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_Building_Module › The Preview](../../../Technical_Design/Building/_Building_Module.md#the-preview)

## Purpose

Shows a player on the floor where a station or a storage would stand, and whether it may ([M_Station_Building › Where a Place Is Allowed](../../02_Systems/Building/M_Station_Building.md#where-a-place-is-allowed)). Only the player who places or rearranges sees it.

## Elements

| Element | Shows |
| --- | --- |
| The grid | The lines of the cells, while a player places or rearranges |
| The body | What would stand there, a little above the floor, in front of the player. It jumps from cell to cell |
| The cells it would cover | Coloured plates: one colour where the place is allowed, another where it is not |
| The cell in front of it | A paler plate of the same colour |

## States

- **Placing something new, or moving:** all of it. What is moved goes on standing in its old place.
- **Rearranging, with nothing chosen yet:** the grid, and plates under the station or the storage the player stands before.
- **Not allowed:** the other colour. The prompt says why ([UI_Interaction_Prompt](../Hud/UI_Interaction_Prompt.md)).

## Used By

- [M_Station_Building](../../02_Systems/Building/M_Station_Building.md)

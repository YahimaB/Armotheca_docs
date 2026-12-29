---
id: UI_Technology_Tree
type: ui
category: Screens
status: Draft
---

# Technology Tree

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Technology Tree](../../../Technical_Design/UI/_UI_Module.md#technology-tree)

## Purpose

Shows the eight tiers and lets a player choose what the team researches next. Opens at the lectern of the Armoury; the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Tiers | Scrollable list, one Row per tier | Name, new states and conditions, and whether the tier is open, reached or complete | [M_Research](../../02_Systems/Progression/M_Research.md) |
| Researches | Widgets in each row: first the stations, then the new works for old stations, then the three modifiers | Name, ★, and how far it is: not open, open, chosen with its points, done. A new work stays not open until its station is researched | [M_Research](../../02_Systems/Progression/M_Research.md) |
| Name and description | Title and Label on the right | What the selected station, work or modifier does | [_Prop_List](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree), [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Unlocks | List of Labels | What a station makes, what a new work makes and at which station, or the materials a modifier takes; what is not researched yet is dimmed | [_Item_List](../../03_Entities/Items/_Item_List.md#materials) |
| Cost | Label and progress bar | Points paid and points needed | [Progression › Research](../../06_Balancing/Progression.md#research) |
| Pattern | Label | Which weapon counts: any sword, or a weapon with one of three named modifiers | [M_Research](../../02_Systems/Progression/M_Research.md) |
| Opens | Label, only where it applies | A door, a room, an arena or a client that follows from it | [M_Research › What the Workshop Tiers Gated](../../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated) |
| Choose | Button | Makes it the team's research | [M_Research](../../02_Systems/Progression/M_Research.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Not open | Dark, with the modifier tier that would open it |
| Open | Lit; the Choose button is on |
| Chosen | A gold frame and the progress bar; the Choose button says "Chosen" |
| Done | Filled, with a check mark |

## Input & Navigation

Interact at the lectern opens it. Up and down move between tiers, left and right inside one. Close, Escape or the gamepad's Start button closes it.

## Feedback

Choosing and finishing a research is a message to everyone. When a research is done, the racks light up and a chime names what it unlocked.

## Used By

- [M_Research](../../02_Systems/Progression/M_Research.md)
- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Open Questions

- Icons of stations and modifiers exist as vector drawings for the picture of the tree. Do they fit the UI style?

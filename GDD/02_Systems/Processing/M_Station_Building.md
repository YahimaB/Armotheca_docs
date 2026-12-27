---
id: M_Station_Building
type: mechanic
system: Processing
status: Draft
---

# Station Building

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Station Catalog](../../../Technical_Design/Processing/_Processing_Module.md#station-catalog)

## Summary

The building menu shows every station the team could build: what it is for, what it takes and what it would cost. Building itself is not in the game yet.

## Rules

1. Every researched station ([M_Research](../Progression/M_Research.md)) has an entry: its name, a short description, the materials it accepts and its building cost.
2. The accepted materials come from the station's recipes ([M_Resource_Processing](M_Resource_Processing.md)); a station that takes parts lists the kind of part ("Rough Hilt").
3. A building cost is gold from the shared treasury ([M_Currencies](../Progression/M_Currencies.md)) plus raw resources from the workshop's storage.
4. Links and stores are built from the same menu and placed on the same grid; vessels are taken from it ([M_Material_Transport](M_Material_Transport.md)).
5. Until building exists, the menu can be opened anywhere in a session and its Build button stays dark.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `B` | D-pad up | Open the building menu |

## Tunable Parameters

Values: [Processing › Station Building](../../06_Balancing/Processing.md#station-building)

| Parameter | Meaning |
| --- | --- |
| Gold | Paid from the treasury |
| Materials | Raw resources taken from storage |

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md)

## Dependencies

- [M_Resource_Processing](M_Resource_Processing.md): the stations and their recipes.
- [M_Research](../Progression/M_Research.md): which stations the team may build.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Open Questions

- Where does a built station go: the void room's grid, a free spot in the workshop, or both?
- The build settled that gold buys no stations ([Changelog](../../00_Overview/Changelog.md)). A gold cost reverses that: decide before building is added.
- Can the team build a second copy of a station it already has?
- Building costs exist for the cut stations only ([Processing › Station Building](../../06_Balancing/Processing.md#station-building)); the stations of the technology tree have none yet.
- Stations stand under the open sky ([M_Material_States](M_Material_States.md)). Which of them stand in the Workshop Hall and which in a void room?

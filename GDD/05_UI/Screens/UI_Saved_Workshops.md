---
id: UI_Saved_Workshops
type: ui
category: Screens
status: Draft
---

# Saved Workshops

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Saved Workshops](../../../Technical_Design/UI/_UI_Module.md#saved-workshops)

## Purpose

Where a player who hosts chooses the workshop to go on with, or begins a new one ([M_Workshop_Save](../../02_Systems/Progression/M_Workshop_Save.md)). It lies between [UI_Main_Menu](UI_Main_Menu.md) and [UI_Lobby](UI_Lobby.md).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Choose a workshop" | |
| `Places_Panel` | Panel with one `Place_Widget` for each place | The places | [M_Workshop_Save › Several Workshops](../../02_Systems/Progression/M_Workshop_Save.md#several-workshops) |
| `Place_Widget` | Widget | Its number, and of the workshop there: gold and reputation, how many researches are done, how long it has been played and when last. Of a free place: "New workshop". Of one that cannot be opened: why | [M_Workshop_Save](../../02_Systems/Progression/M_Workshop_Save.md) |
| `Play_Button` | Button, in each place | Hosts a session with this workshop and leads to the lobby: `Continue`, or `Begin` in a free place | [F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session) |
| `Delete_Button` | Button, in each place that is not free | Asks first: the button then reads `Delete for good?`, and only a second press deletes | [M_Workshop_Save › Several Workshops](../../02_Systems/Progression/M_Workshop_Save.md#several-workshops) |
| `Back_Button` | Button | Back to [UI_Main_Menu](UI_Main_Menu.md) | |

## States

- **Hosting:** [UI_Notice](../Popups/UI_Notice.md) lies over the screen with the wait and a button to cancel it. When hosting fails, it tells the reason.
- **A workshop that cannot be opened:** `Play_Button` is off. `Delete_Button` works.
- **The question of `Delete_Button`** is taken back when the selection leaves it.

## Input & Navigation

- Opens with `Host_Button` of the main menu. Keyboard and gamepad start on `Play_Button` of the workshop that was played last, or of the first place.
- The back button and `Back_Button` lead back to the main menu.

## Used By

- [M_Workshop_Save](../../02_Systems/Progression/M_Workshop_Save.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)

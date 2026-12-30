---
id: UI_Main_Menu
type: ui
category: Screens
status: Draft
---

# Main Menu

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Main Menu](../../../Technical_Design/UI/_UI_Module.md#main-menu)

## Purpose

The first screen of the game and the one every session returns to. Here a player says who they are, and hosts a session or goes on to join one.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the game | |
| `PlayerName_InputField` | InputField | The player's name, as teammates will see it | The saved settings of this machine |
| `Host_Button` | Button | Hosts a session and leads to the lobby | [F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session) |
| `Join_Button` | Button | Opens [UI_Join](UI_Join.md) | |
| `Settings_Button` | Button | Opens [UI_Settings](UI_Settings.md) | |
| `Quit_Button` | Button | Closes the game | |
| `Version_Value` | Value | The version of the game, which a host and a guest must share | |

## States

- **Hosting:** [UI_Notice](../Popups/UI_Notice.md) lies over the screen with the wait and a button to cancel it. When hosting fails, it tells the reason.
- **After a session:** when a session ended for a reason the player did not choose, the notice tells it here.

## Input & Navigation

- Opens when the game starts and when a session ends.
- Keyboard and gamepad start on `Host_Button`. The back button does nothing here: there is nothing behind this screen.
- A changed name is kept when the field is left.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

## Waits for Later Steps

- **Continue the workshop and start over:** with the save of the workshop's progress, in Progression.

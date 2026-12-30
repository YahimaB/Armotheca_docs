---
id: UI_Lobby
type: ui
category: Screens
status: Draft
---

# Lobby

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Join and Lobby](../../../Technical_Design/UI/_UI_Module.md#join-and-lobby)

## Purpose

Where a team gathers before the game: who is here, who is ready, and the start. The rules it shows are those of the session ([F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The lobby's name, which carries the host's name | [F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session) |
| `Address_Value` | Value | For the host: the address guests on the same network type in. For a guest: that they are connected | |
| `Members_Panel` | Panel | One `Player_Widget` per place of the session | The lobby's member list |
| `Player_Widget` | Widget | A player's colour and name, and whether they are the host, ready or still waiting. The own row is marked. A free place shows as an open slot, dimmed | The lobby's member list |
| `Status_Text` | Text | What the lobby waits for | |
| `Start_Button` | Button | Host only: starts the game | |
| `Ready_Button` | Button | Guest only: says ready, or takes it back; its caption names what a press would do | |
| `Leave_Button` | Button | Leaves the session and returns to [UI_Main_Menu](UI_Main_Menu.md) | |

## States

- **Host:** sees `Start_Button`, which is off until the game may start. The status says whether everyone is ready or who is waited for.
- **Guest:** sees `Ready_Button` instead. The status says that the host starts the game.
- **Loading:** once the host has started, the status says that the workshop loads, and the start cannot be pressed again.
- **The session ends** while the lobby is open: the main menu returns with the reason ([UI_Notice](../Popups/UI_Notice.md)).

## Input & Navigation

- Opens when hosting or joining has succeeded, and closes when the game has loaded.
- Keyboard and gamepad start on `Start_Button` for the host and on `Ready_Button` for a guest.
- The back button does nothing here: leaving a session is a choice made with `Leave_Button`.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

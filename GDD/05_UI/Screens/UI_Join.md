---
id: UI_Join
type: ui
category: Screens
status: Draft
---

# Join

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Join and Lobby](../../../Technical_Design/UI/_UI_Module.md#join-and-lobby)

## Purpose

Finds a session to join: the lobbies on the local network are listed by themselves, and any other host is reached by address.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Join a workshop" | |
| `LobbyList_Panel` | Panel | The lobbies found on the local network | The search of the local network |
| `Lobby_Widget` | Widget | One lobby: its name, how many players it has of how many it takes, and whether it can be joined. Pressing it joins | The lobby's answer to the search |
| `Status_Text` | Text | That the search runs, that it found nothing, or that it failed | |
| `Refresh_Button` | Button | Searches again | |
| `Address_InputField` | InputField | The address of a host; it starts with the last one joined | The saved settings of this machine |
| `Connect_Button` | Button | Joins the host at that address | |
| `Back_Button` | Button | Returns to [UI_Main_Menu](UI_Main_Menu.md) | |

## States

- **Searching:** starts whenever the screen opens. `Refresh_Button` is off until the search has ended, and the last result stays until the new one is there.
- **A search that failed** shows no lobbies and says so in `Status_Text`, with the advice to try again or to join by address. `Refresh_Button` is on again.
- **A lobby that cannot be joined** says why in place of its state, and cannot be pressed: it is full, or its host runs another version of the game. A lobby whose game has started can still be joined ([F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session)).
- **Joining:** [UI_Notice](../Popups/UI_Notice.md) lies over the screen with the wait and a button to cancel it. When the join fails, it tells the reason and this screen stays.
- **An empty address** does nothing.

## Input & Navigation

- Keyboard and gamepad start on `Connect_Button`, not in the address field, where a gamepad would be caught in typing.
- The back button returns to the main menu. In the address field it first ends the typing.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

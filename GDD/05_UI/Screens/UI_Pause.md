---
id: UI_Pause
type: ui
category: Screens
status: Draft
---

# Pause

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Pause](../../../Technical_Design/UI/_UI_Module.md#pause)

## Purpose

The way out of a running game, and the way to the settings from inside it. The game does not stop behind it ([F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Paused" | |
| `Resume_Button` | Button | Closes the screen | |
| `Settings_Button` | Button | Opens [UI_Settings](UI_Settings.md) | |
| `Leave_Button` | Button | Leaves the session and returns to [UI_Main_Menu](UI_Main_Menu.md). For the host this ends the session for everybody ([F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session)) | |

## States

- **Open:** the player's character gets no input and stands where it is. A hold it was in ends ([M_Continuous_Interaction › What Ends a Hold](../../02_Systems/Interaction/M_Continuous_Interaction.md#what-ends-a-hold)).

## Input & Navigation

- The pause button (`Escape`, Start on a gamepad) opens it while no other screen is open. The back button closes it.
- Keyboard and gamepad start on `Resume_Button`.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

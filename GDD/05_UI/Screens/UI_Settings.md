---
id: UI_Settings
type: ui
category: Screens
status: Draft
---

# Settings

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Settings and Controls](../../../Technical_Design/UI/_UI_Module.md#settings-and-controls)

## Purpose

The preferences of this machine: how loud the game is, how looking around feels and how it is displayed. Every change counts at once and is kept; there is nothing to confirm.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Settings" | |
| `Audio_Section` | Section | `MasterVolume_Slider` with its value in percent | The saved settings of this machine |
| `Play_Section` | Section | `LookSensitivity_Slider` with its value, and `InvertLook_Toggle` for looking up and down | The saved settings; what they scale: [Movement › Camera](../../06_Balancing/Movement.md#camera) |
| `Display_Section` | Section | `Fullscreen_Toggle`, `VSync_Toggle`, and `Quality_Button`, which names the quality level and steps to the next one | The saved settings |
| `Controls_Button` | Button | Opens [UI_Controls](UI_Controls.md) | |
| `Back_Button` | Button | Returns to where the screen was opened from | |

## Input & Navigation

- Opens from [UI_Main_Menu](UI_Main_Menu.md) and from [UI_Pause](UI_Pause.md); the back button returns there.
- Keyboard and gamepad start on `MasterVolume_Slider`; left and right move a slider.

## Used By

- [_Movement_System](../../02_Systems/Movement/_Movement_System.md): the look settings.

## Waits for Later Steps

- **Music volume:** with Feedback, which plays music.
- **Skipping mini-games:** with Processing.
- **Colour vision:** with the first interface that warns or rates by colour.

---
id: UI_Controls
type: ui
category: Screens
status: Draft
---

# Controls

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Settings and Controls](../../../Technical_Design/UI/_UI_Module.md#settings-and-controls)

## Purpose

Shows which button does what, and lets a player give every action of the game another button, for keyboard and mouse and for a gamepad.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Controls" | |
| `Binding_Widget` | Row | One action of the game: its name, a button with its key or mouse button, and a button with its gamepad button. Walking has a row per direction, for the keyboard only | The actions of [_Movement_System](../../02_Systems/Movement/_Movement_System.md) and of [M_Targeting](../../02_Systems/Interaction/M_Targeting.md#player-input) |
| `Hint_Text` | Text | What to do now | |
| `Reset_Button` | Button | Gives every action the button it had at first | |
| `Back_Button` | Button | Returns to [UI_Settings](UI_Settings.md) | |

## States

- **Waiting for a button:** after a press on one of a row's two buttons, that button shows "…" and the hint asks for a key or a gamepad button. The next button pressed on that device is the new one.
- **A button that is already taken is swapped:** the action that had it gets the button this action had, so no action is ever without one and no button does two things.
- **Cancelled:** the back button ends the waiting and changes nothing.
- **Not offered:** pausing and going back, so that a player can always get out of the game and out of a screen whatever they changed; looking around, which is the mouse and the right stick; and walking with the left stick.
- **A change is kept at once.** Where the game names a button, it follows ([UI_Interaction_Prompt](../Hud/UI_Interaction_Prompt.md#states)).

## Input & Navigation

- Opens from [UI_Settings](UI_Settings.md); the back button returns there.
- Keyboard and gamepad start on `Back_Button`.

## Used By

- [_Movement_System](../../02_Systems/Movement/_Movement_System.md), [_Interaction_System](../../02_Systems/Interaction/_Interaction_System.md): the actions that can be changed.

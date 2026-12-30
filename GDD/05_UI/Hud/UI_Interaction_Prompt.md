---
id: UI_Interaction_Prompt
type: ui
category: Hud
status: Draft
---

# Interaction Prompt

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Interaction Prompt](../../../Technical_Design/UI/_UI_Module.md#interaction-prompt)

## Purpose

Names the action before it happens, for whatever the player is facing ([M_Targeting](../../02_Systems/Interaction/M_Targeting.md)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the target | [M_Targeting › The Target](../../02_Systems/Interaction/M_Targeting.md#the-target) |
| `Press_Value` | Value | The button and what a press does: `[E] Open` | [M_Targeting › The Three Inputs](../../02_Systems/Interaction/M_Targeting.md#the-three-inputs) |
| `Hold_Value` | Value | The button and what a hold does: `[Hold E] Turn` | [M_Targeting › The Three Inputs](../../02_Systems/Interaction/M_Targeting.md#the-three-inputs) |
| `Option_Value` | Value | The options button and what it does: `[F] Lock`, or `[Hold F] Unwind` for an option that takes time | [M_Targeting › Options](../../02_Systems/Interaction/M_Targeting.md#options) |
| `Progress_Bar` | Bar | How far the work on the target is | [M_Continuous_Interaction › Progress](../../02_Systems/Interaction/M_Continuous_Interaction.md#progress) |

## States

- **No target:** nothing is shown.
- **One line per input.** A target that has nothing for an input has no line for it.
- **Cannot be done now:** the line of a press or a hold is dimmed, has no button and ends with the reason: `Open: Locked`, `Turn: Busy`.
- **Progress:** the bar shows while the target has progress, also when it is kept progress nobody holds at the moment.
- **Button names** are those the player chose, for the device they used last. They change as soon as the player takes the other device or changes a button ([UI_Controls](../Screens/UI_Controls.md)).

## Used By

- Every interaction ([_Interaction_System](../../02_Systems/Interaction/_Interaction_System.md)).

## Waits for Later Steps

- **A press line that says whether it takes or gives:** with Inventory.

---
id: UI_Interaction_Prompt
type: ui
category: Hud
status: Draft
---

# Interaction Prompt

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Interaction Prompt](../../../Technical_Design/UI/_UI_Module.md#interaction-prompt); what a target offers: [_Interaction_Module › Targeting](../../../Technical_Design/Interaction/_Interaction_Module.md#targeting)

## Purpose

Names the action before it happens, for whatever the player is facing ([M_Targeting](../../02_Systems/Interaction/M_Targeting.md)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the target | [M_Targeting › The Target](../../02_Systems/Interaction/M_Targeting.md#the-target) |
| `Press_Value` | Value | The button and what a press does: `[E] Open`. A press that moves a unit says whether it takes or gives, and the item: `[E] Take Iron Ingot` | [M_Targeting › A Press](../../02_Systems/Interaction/M_Targeting.md#a-press) |
| `Hold_Value` | Value | The button and what a hold does: `[Hold E] Turn`. A hold that takes a loose stack names the item and how many units it would take: `[Hold E] Take Iron Ingot ×5` | [M_Targeting › A Hold](../../02_Systems/Interaction/M_Targeting.md#a-hold) |
| `Option_Value` | Value | The options button and what it does: `[F] Lock`, or `[Hold F] Unwind` for an option that takes time. At a storage it opens the window: `[F] Open`. Where it takes a stack, as at a leftover tray, it says how many units that would be: `[F] Take a stack ×12`. A target with several options shows `[F] Options` | [M_Targeting › Options](../../02_Systems/Interaction/M_Targeting.md#options) |
| `Progress_Bar` | Bar | How far the work on the target is | [M_Continuous_Interaction › Progress](../../02_Systems/Interaction/M_Continuous_Interaction.md#progress) |

## States

- **No target:** nothing is shown.
- **One line per input.** A target that has nothing for an input has no line for it.
- **Cannot be done now:** the line of a press or a hold is dimmed, has no button and ends with the reason: `Open: Locked`, `Turn: Busy`, `Take Iron Ingot: Backpack full`, `Give: Nothing to give`, `Fill: Full`, and at a station what the job waits for: `Pump: Units missing`, `Stir: Fire is out`. While a player places a station or a storage, it says why the place is not allowed: `Set down: No room`. In the helpers mode it says why a helper cannot be set or a line not be laid: `Set a helper: None in the backpack for this place`, `Lay the line: Too far away`.
- **Progress:** the bar shows while the target has progress, also when it is kept progress nobody holds at the moment.
- **Button names** are those the player chose, for the device they used last. They change as soon as the player takes the other device or changes a button ([UI_Controls](../Screens/UI_Controls.md)).

## Used By

- Every interaction ([_Interaction_System](../../02_Systems/Interaction/_Interaction_System.md)).

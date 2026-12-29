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
| Prompt | Label | Button, verb and object name: `[E] Pick up Iron Ore`, `[Hold E] Pump Bellows` | [M_Targeting](../../02_Systems/Interaction/M_Targeting.md) |
| Options | Label; a short List where the target has several | The options button and what it does: `[F] Choose work`, `[Hold F] Plant Rig` | [M_Targeting › Options](../../02_Systems/Interaction/M_Targeting.md#options) |
| Progress | Bar | Fill of a continuous interaction | [M_Continuous_Interaction](../../02_Systems/Interaction/M_Continuous_Interaction.md) |

## States

- **Press** and **hold:** one line each; an object that offers both shows both, e.g. the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md). The press line says whether it takes or gives.
- **Options:** one more line where the target has an option that can be done now. With several, the options button opens them as a list at the prompt.
- **Busy** on exclusive stations in use.
- **Invalid** with a short reason (`Wrong part for this socket`, `Backpack full`).

## Used By

- Every interaction ([_Interaction_System](../../02_Systems/Interaction/_Interaction_System.md)), above all in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md) and [F03_Expeditions](../../01_Features/F03_Expeditions.md).

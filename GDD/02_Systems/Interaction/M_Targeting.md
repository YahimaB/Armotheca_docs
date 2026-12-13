---
id: M_Targeting
type: mechanic
system: Interaction
status: Draft
---

# Targeting & Prompts

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Technical Specifications](../../../Technical_Design/Interaction/_Interaction_Module.md#technical-specifications)

## Summary

The game picks one best target in front of the player and names the action before it happens.

## Rules

1. The best target is chosen within a short reach, favouring the object closest to the facing direction.
2. Only this target gets a prompt. It names the object and what a press and a hold would do ([UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)).
3. Context changes the verb: facing a bench socket with a blade in hand shows `Place Blade`; with empty hands it shows `Take Blade`.
4. Invalid actions show a short reason instead of failing silently.

## Tunable Parameters

Values: [Interaction › Targeting](../../06_Balancing/Interaction.md#targeting)

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md); every feature with interactions.

---
id: M_Instant_Interaction
type: mechanic
system: Interaction
status: Draft
---

# Instant Interaction

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › The Three Inputs](../../../Technical_Design/Interaction/_Interaction_Module.md#the-three-inputs)

## Summary

Triggered on a button press and resolved immediately: a press of interact, or of the options button for an option that takes no time ([M_Targeting › The Three Inputs](M_Targeting.md#the-three-inputs)).

## Rules

An instant interaction has no progress and cannot be interrupted: it has happened or it has not.

- **The target decides what its use is.** A gate opens or closes, a board is read.
- **A use can change the target for everyone:** a gate that one player opens is open for all, and a player who joins later finds it open.
- **A use can also be for the acting player alone:** a board opens its screen only for the player who read it, and nobody else sees or waits for it.
- **When two players use a target at the same moment,** the second press does not undo the first: two players who open a gate at once find it open.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

## Waits for Later Steps

- **Pick up, drop, place, snap and take:** the presses that move an item, with Inventory.
- **Dispatch** of a weapon at the mail tube: with Orders.

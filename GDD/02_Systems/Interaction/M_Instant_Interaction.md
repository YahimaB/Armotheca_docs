---
id: M_Instant_Interaction
type: mechanic
system: Interaction
status: Draft
---

# Instant Interaction

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › The Three Inputs](../../../Technical_Design/Interaction/_Interaction_Module.md#the-three-inputs), [Moving Units](../../../Technical_Design/Interaction/_Interaction_Module.md#moving-units)

## Summary

Triggered on a button press and resolved immediately: a press of interact, or of the options button for an option that takes no time ([M_Targeting › The Three Inputs](M_Targeting.md#the-three-inputs)). A press of interact moves one unit between the target and the backpack, or it is the one use of a target that holds no items.

## Rules

An instant interaction has no progress and cannot be interrupted: it has happened or it has not.

- **The target decides what its use is.** A gate opens or closes, a board is read.
- **A use can change the target for everyone:** a gate that one player opens is open for all, and a player who joins later finds it open.
- **A use can also be for the acting player alone:** a board opens its screen only for the player who read it, the mailbox its letters ([E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md)) and a storage its window ([M_Material_Storage › The Window](../Inventory/M_Material_Storage.md#the-window)). Nobody else sees or waits for it.
- **When two players use a target at the same moment,** the second press does not undo the first: two players who open a gate at once find it open.

### Presses That Move a Unit

A press at a target that holds items takes one unit or gives one: [M_Targeting › A Press](M_Targeting.md#a-press). Dropping is no press at a target: it is an action of the backpack screen ([M_Inventory_Player › Dropping](../Inventory/M_Inventory_Player.md#dropping)). Two players who take the last unit at the same moment: [M_Inventory › When a Move Happens](../Inventory/M_Inventory.md#when-a-move-happens).

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Storage](../../05_UI/Screens/UI_Storage.md)

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md), [F01_Commissions](../../01_Features/F01_Commissions.md)

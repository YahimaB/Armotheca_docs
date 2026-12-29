---
id: M_Instant_Interaction
type: mechanic
system: Interaction
status: Draft
---

# Instant Interaction

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Architecture](../../../Technical_Design/Interaction/_Interaction_Module.md#architecture--implementation-approaches)

## Summary

Triggered on a button press and resolved immediately. A press moves one item between the target and the backpack, or it is the one use of a target that holds no items ([M_Targeting › A Press](M_Targeting.md#a-press)).

## Rules

| Interaction | Target | Result |
|---|---|---|
| Pick up | Loose item in the world | The item goes into the backpack |
| Drop | A slot in the backpack screen ([UI_Backpack](../../05_UI/Screens/UI_Backpack.md)) | The item lands on the floor in front of the player |
| Place / Snap | Station socket, counter, crate | The first item in the backpack that the target accepts goes into it |
| Take | Filled socket / output tray | The item goes into the backpack |
| Open / Use | Door, letter, mailbox, lever | Object-specific action |
| Dispatch | Outgoing mail tube, with a weapon in the backpack | Submits the weapon to an order ([M_Letter_Flow](../Orders/M_Letter_Flow.md)) |

A press takes before it gives: where a target both offers an item and accepts one, the item it offers is taken first ([M_Targeting › A Press](M_Targeting.md#a-press)). How items get into the backpack and out of it: [M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting).

## Player Input

A press of interact ([M_Targeting › Player Input](M_Targeting.md#player-input)). Dropping is an action of the backpack screen.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md)

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md), [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)

---
id: E_Player
type: entity
category: Player
status: Draft
---

# Player

> **Overview:** [Vision](../../../00_Overview/Vision.md) · **Technical:** [_Movement_Module › The Player Character](../../../../Technical_Design/Movement/_Movement_Module.md#the-player-character), [_Interaction_Module › Targeting](../../../../Technical_Design/Interaction/_Interaction_Module.md#targeting), [_Inventory_Module › Player Inventory](../../../../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)

## Description & Role

An artisan of the Armotheca. Every player has the same abilities: there are no classes, and any player can work any bench, enter any owned door or fight with any weapon. 1–4 players share the workshop ([F07_Co_Op](../../../01_Features/F07_Co_Op.md)).

## Behaviour & States

A player's character is grounded, airborne, rolling or rooted at a target. What each state allows: [_Movement_System › Interactions](../../../02_Systems/Movement/_Movement_System.md#interactions).

What a player has is in their player inventory ([M_Inventory_Player](../../../02_Systems/Inventory/M_Inventory_Player.md)), and it does not change how they move.

## Mechanics

- Movement: [M_Walk](../../../02_Systems/Movement/M_Walk.md), [M_Sprint](../../../02_Systems/Movement/M_Sprint.md), [M_Jump](../../../02_Systems/Movement/M_Jump.md), [M_Roll](../../../02_Systems/Movement/M_Roll.md)
- Interaction: [M_Targeting](../../../02_Systems/Interaction/M_Targeting.md), [M_Instant_Interaction](../../../02_Systems/Interaction/M_Instant_Interaction.md), [M_Continuous_Interaction](../../../02_Systems/Interaction/M_Continuous_Interaction.md)
- Inventory: [M_Inventory_Player](../../../02_Systems/Inventory/M_Inventory_Player.md)

## UI

- [UI_Interaction_Prompt](../../../05_UI/Hud/UI_Interaction_Prompt.md): what the object in front of the player offers.
- [UI_Player_Name](../../../05_UI/World/UI_Player_Name.md): the name above a teammate.
- [UI_Backpack](../../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../../05_UI/Hud/UI_Weapon_Slots.md): what the player has.

## Art & Audio References

- Look and concept art: [Player](../../../../Art_Direction/01_Shared/Player.md).

## Waits for Later Steps

What a player is on `master` beyond a character that moves ([Rebuild_Plan](../../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Health, the downed state and the weapons' attacks:** with Combat.
- **Health on screen:** with Combat.

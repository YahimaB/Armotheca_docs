---
id: M_Continuous_Interaction
type: mechanic
system: Interaction
status: Draft
---

# Continuous Interaction

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Architecture](../../../Technical_Design/Interaction/_Interaction_Module.md#architecture--implementation-approaches)

## Summary

Triggered by holding the button. A progress indicator fills over time; releasing the button pauses progress. A hold of interact does the target's own job, and an option that takes time is held on the options button ([M_Targeting › A Hold](M_Targeting.md#a-hold), [Options](M_Targeting.md#options)).

## Rules

| Interaction | Target | Notes |
|---|---|---|
| Harvest | Resource node | Each strike is one hit on the node ([M_Harvesting](../Exploration/M_Harvesting.md)). |
| Work station | Every station that wants hands | May include an optional timing mini-game ([M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md)). |
| Revive | Downed teammate | [M_Health_And_Downed](../Combat/M_Health_And_Downed.md) |
| Empty the backpack | Chute, shelves, supply hatch or store | Gives as many items as the target has room for. One item for a press is the instant alternative ([M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting)). |
| Plant a rig | Resource node, with a rig in the backpack | An option of the node, held on the options button; harvesting keeps the hold of interact ([M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md)) |
| Sweep up a pile | Spilled powder | [M_Item_Conditions › Mishaps](../Inventory/M_Item_Conditions.md#mishaps) |

1. **Interruptible:** moving away, rolling, taking a hit or releasing the button stops the interaction. Progress is **kept** on the object for a short time before decaying, so an interrupted player can resume.
2. **Cooperative stations:** objects can declare a maximum number of simultaneous helpers; each extra helper adds progress speed.
3. **Exclusive stations:** some objects (e.g. the anvil strike) accept only one player at a time; others see a "Busy" prompt.
4. **Movement lock:** the player is rooted while interacting but can always cancel with roll or by releasing the button.

## Player Input

Hold interact, or hold the options button for an option that takes time ([M_Targeting › Player Input](M_Targeting.md#player-input)).

## Tunable Parameters

- **Progress hold time, helper bonus, emptying the backpack:** [Interaction › Continuous Interaction](../../06_Balancing/Interaction.md#continuous-interaction)
- **Duration of the others:** [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes), [Processing › Stations](../../06_Balancing/Processing.md#stations), [Combat › Health and Downed](../../06_Balancing/Combat.md#health-and-downed)

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): hold prompt and progress fill.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)

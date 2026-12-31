---
id: M_Continuous_Interaction
type: mechanic
system: Interaction
status: Draft
---

# Continuous Interaction

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Holds](../../../Technical_Design/Interaction/_Interaction_Module.md#holds), [Moving Units](../../../Technical_Design/Interaction/_Interaction_Module.md#moving-units)

## Summary

Triggered by holding the button: interact, or the options button for an option that takes time ([M_Targeting › The Three Inputs](M_Targeting.md#the-three-inputs)). A progress indicator fills over time and the action is done when it is full.

**Contents:** [Progress](#progress) · [Holding Together](#holding-together) · [What Ends a Hold](#what-ends-a-hold) · [Rooted](#rooted) · [Holds That Strike](#holds-that-strike) · [Holds That Move Units](#holds-that-move-units)

## Progress

Progress belongs to the object, not to the player, so work that was begun is not thrown away by a short interruption.

- **Progress fills while the button is held** and stops when the hold ends.
- **It is kept on the object for a short time.** A player who comes back within it, or another player, goes on where the work stopped. After that time the progress is lost.
- **A full bar does the action.** A job that repeats, such as turning a crank or working a station, starts the next round with what was left over, and ends when there is nothing more to do.

## Holding Together

Some jobs go faster with more hands, others are for one player at a time. The target says which.

- **A target says how many players can hold it at once.**
- **Each extra player adds speed,** by the same share for every target.
- **A target whose places are all taken is busy** for everyone else, and its prompt says so.

## What Ends a Hold

A hold never traps a player and never goes on without one.

- **Releasing the button** ends it, and so does a screen that opens over the game.
- **A roll** ends it.
- **Getting out of reach** ends it, however that happened.
- **Leaving the session** ends it: the place at the target is free again at once.

## Rooted

A player who holds is rooted until the hold ends. What a rooted character can do: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions).

## Holds That Strike

Where a component is made, letting go of the button is an act of its own: it strikes, and the moment decides how well ([M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md)). Such a hold keeps no progress: the bar begins anew with every strike, and what stays on the object are the strikes that were made.

## Holds That Move Units

Two holds move units: taking a loose stack, which at a pile of powder is the sweeping up ([M_Item_Conditions › A Pile](../Inventory/M_Item_Conditions.md#a-pile)), and filling a storage ([M_Material_Storage](../Inventory/M_Material_Storage.md#filling-and-taking)) or a station that works alone ([M_Material_Processing](../Processing/M_Material_Processing.md#using-a-station)). How many units each moves: [M_Targeting › A Hold](M_Targeting.md#a-hold).

- **The units move when the bar is full,** all at once.
- **Each is for one player at a time.**

## Tunable Parameters

Values: [Interaction › Continuous Interaction](../../06_Balancing/Interaction.md#continuous-interaction). How long a job takes and how many players can hold it is told with its target; for a loose stack and a pile: [Inventory › Scene Inventory](../../06_Balancing/Inventory.md#scene-inventory) and [Mishaps](../../06_Balancing/Inventory.md#mishaps); for a storage: [Storage](../../06_Balancing/Inventory.md#storage); for the work of a station: [Processing › Stations](../../06_Balancing/Processing.md#stations).

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): the hold line and the progress bar.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)

## Waits for Later Steps

- **The other holds of the game:** harvesting a node and planting a rig with Exploration, reviving a teammate with Combat.
- **A hit that ends a hold:** with Combat, the first system that deals damage.

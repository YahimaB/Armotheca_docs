---
id: M_Targeting
type: mechanic
system: Interaction
status: Draft
---

# Targeting & Prompts

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Technical Specifications](../../../Technical_Design/Interaction/_Interaction_Module.md#technical-specifications)

## Summary

The game picks one best target in front of the player and names the action before it happens. Every target is used with the same three inputs, and each input means one thing.

**Contents:** [The Target](#the-target) · [The Three Inputs](#the-three-inputs) · [A Press](#a-press) · [A Hold](#a-hold) · [Options](#options)

## The Target

- **One target at a time.** The best target is chosen within a short reach, favouring the object closest to the facing direction.
- **Only this target gets a prompt.** It names the object and what a press, a hold and the options button would do ([UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)).
- **Context changes the verb.** It depends on the target and on what the backpack holds: an empty bench socket shows `Place Blade` to a player with a Blade in the backpack, and a filled socket shows `Take Blade`.
- **An invalid action shows a short reason** instead of failing silently.

## The Three Inputs

A player never has to guess what a button does. The backpack decides which item moves, never which kind of thing happens.

| Input | What it does | Examples |
| --- | --- | --- |
| Press interact | Moves one item between the target and the backpack. At a target that holds no items it is the target's one use | Take a product, load a unit, pick an item up; open a door, read a letter |
| Hold interact | Does the target's own job, the thing it is there for | Work a station, harvest a node, revive a teammate, empty the backpack into a store |
| Options button | Everything else the target can do | Choose what a station makes, plant a rig at a node, take a helper off |

## A Press

A press moves one item, and it takes before it gives.

- **It takes** when the target has something to take and the backpack has room for it.
- **Otherwise it gives** the first item in the backpack that the target accepts and has room for ([M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting)).
- **One press never does both,** and the prompt names which of the two it will be.
- **What a target offers to take** is told with the target: a station offers its product, a store one unit, a socket its part.

The actions of a press: [M_Instant_Interaction](M_Instant_Interaction.md).

## A Hold

A hold does the one job the target is there for, and that job does not change with what the backpack holds.

- **A hold never gives or takes a single item.** Where the target's job is to be filled, as with a store, the shelves, the Aether Chute and the supply hatch, a hold gives as many items as there is room for.
- **A target without a job of its own has no hold.**

The actions of a hold: [M_Continuous_Interaction](M_Continuous_Interaction.md).

## Options

An option is anything a target can do that is neither moving an item nor its own job.

- **Options have their own button,** so they never compete with a press or a hold. A node is harvested with a hold, whether or not a rig is in the backpack; the rig is planted with the options button.
- **An option is offered only when it can be done:** planting a rig only with a rig in the backpack, taking a helper off only where one sits.
- **With one option the button does it. With several it opens a short list at the prompt,** and the player chooses from it.
- **An option that takes time is held,** as a hold of interact is ([M_Continuous_Interaction](M_Continuous_Interaction.md)).

Which options a target has is told with the target.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `E` | Interact | Press: move one item, or use. Hold: the target's own job |
| `F` | North button | Options of the target |

## Tunable Parameters

Values: [Interaction › Targeting](../../06_Balancing/Interaction.md#targeting)

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack a press takes into and gives from.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md); every feature with interactions.

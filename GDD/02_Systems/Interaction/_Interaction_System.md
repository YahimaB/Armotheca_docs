---
id: _Interaction_System
type: system
status: Draft
---

# Interaction System

> **Glossary:** [Interaction](../../00_Overview/Glossary.md#interaction) · **Balancing:** [Interaction](../../06_Balancing/Interaction.md) · **Technical:** [_Interaction_Module](../../../Technical_Design/Interaction/_Interaction_Module.md)

## Overview

Almost everything players do beyond running and fighting is an interaction with an object: picking up an ingot, opening a gate, reading a board, working a station, harvesting a node. One model keeps all of these readable and lets the workshop and the realms add new objects without new controls. There are two kinds of interaction: **instant** (one press, immediate result) and **continuous** (press and hold, with visible progress).

Design goals:

- **Three inputs, one meaning each:** a player never has to guess what a button does at an object.
- **Always know what will happen:** a short prompt names the action before it happens.
- **Teamwork through shared objects:** some continuous interactions go faster with more than one player.

References: **Overcooked / PlateUp!** (hold-to-chop progress that every player can read), **Deep Rock Galactic** (hold-to-revive, hold-to-deposit).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Targeting](M_Targeting.md) | Choosing the target and its prompt, and what a press, a hold and the options button mean at every target | Draft |
| [M_Instant_Interaction](M_Instant_Interaction.md) | One-press actions: moving one unit, or the one use of a target | Draft |
| [M_Continuous_Interaction](M_Continuous_Interaction.md) | Hold actions with progress, alone or together, and the holds that move units | Draft |

## Interactions

[M_Targeting](M_Targeting.md) picks one object and says which input reaches which of the other two mechanics ([The Three Inputs](M_Targeting.md#the-three-inputs)). The object decides what it takes from the player's backpack and gives into it ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)).

Movement decides when a player can interact at all, and a hold decides how a player can move: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions).

## Shared State

- **The backpack** (owned by [M_Inventory_Player](../Inventory/M_Inventory_Player.md) of the Inventory system): a press and a hold take into it and give from it.
- **Interaction progress** (owned by [M_Continuous_Interaction](M_Continuous_Interaction.md)): stored on the object and shared by the players who hold it.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Options](../../05_UI/Screens/UI_Options.md)

## Waits for Later Steps

What the design of interaction holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The goal of a physical workshop,** where parts are snapped into sockets: with Crafting. What each mechanic waits for is in its own doc.
- **The targets of the game** (nodes, doors, downed teammates): each with its system. Loose stacks, storages and stations are back; besides them the workshop holds test targets ([Rebuild_Plan › Step 3](../../../Development_Phases/Rebuild_Plan.md#step-3-what-was-left-out)).

## Open Questions

- Should players be able to throw items (Overcooked-style) to speed up the workshop, or does that undermine the "physical choreography" pillar?

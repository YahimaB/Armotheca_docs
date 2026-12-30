---
id: _Inventory_System
type: system
status: Draft
---

# Inventory System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Overview

This system says what an item is and where an item can be. Everything the team gathers, makes and delivers is an item, and wherever a unit of it is, it is in an inventory.

It is the base of the other systems. Every other system moves items and reads them, and none of them says anew what an item is. This system needs none of them: its rules are told without a station, a line or a fight.

On this branch the system holds what an item is. Where an item can be is not back ([Waits for Later Steps](#waits-for-later-steps)).

## Basic Concepts

| Concept | What it is | Told in |
| --- | --- | --- |
| Item | Anything an inventory can hold: a material, a component, a weapon, a helper, a letter or a catalyst | [M_Item › Items](M_Item.md#items) |
| Unit | One piece of an item, whatever the item is: one ingot, one Blade, one pixie. Recipes and stacks count in units | [M_Item › Units](M_Item.md#units) |
| Stack | A number of equal units that lie together in one slot, up to the stack size of their item | [M_Item › Stacks](M_Item.md#stacks) |
| Material State | What a material is. A state is Shaped or Shapeless, and Flame is neither | [M_Item › Material States](M_Item.md#material-states) |
| Material Container | What a unit of a material that is not a solid is kept in and carried in. A vessel is a container too, one that is only for carrying | [M_Item › Material Containers](M_Item.md#material-containers) |
| Material Condition | Something laid on a material on top of its state: Hot, Cold, Charged or Sealed | [M_Item_Conditions › Material Conditions](M_Item_Conditions.md#material-conditions) |
| Clock | The time a unit has left before it fades, sets, thins out or dies | [M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks) |

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Item](M_Item.md) | What an item is, the unit it is counted in and the stack equal units lie in; material states and material containers | Draft |
| [M_Item_Conditions](M_Item_Conditions.md) | The four material conditions, the clock of what does not last and of a stack, and the mishaps | Draft |

## Interactions

The state of a material ([M_Item](M_Item.md)) and the conditions laid on it decide which one clock a unit has ([M_Item_Conditions](M_Item_Conditions.md)). What is left when the clock runs out can be in another state: a paste that set is a lump, and a frozen block that thawed is a liquid again.

## Shared State

- **State, conditions and clock of every unit** (owned by [M_Item](M_Item.md) and [M_Item_Conditions](M_Item_Conditions.md)), read by everything that takes a unit.

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). All of it returns with Inventory, the next step.

- **The inventory itself:** the mechanics `M_Inventory` (groups of slots that each hold a stack, slot count, item filter, the scene inventory, how a unit moves) and `M_Inventory_Player` (weapon slots and backpack), with their concepts, their shared state and their screens.
- **The two design goals of where an item is:** that an item is always somewhere a player can see, and that every place answers the same questions through its owner.
- **The table of the seven inventories** and the open question of the six props whose inventory is not named yet.

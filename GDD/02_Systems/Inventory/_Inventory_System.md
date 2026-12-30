---
id: _Inventory_System
type: system
status: Draft
---

# Inventory System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Overview

This system says what an item is and where an item can be. Everything the team gathers, makes and delivers is an item, and wherever a unit of it is, it is in an inventory: a player's backpack, the slots of a station, a store, a pixie on its way, or loose in a scene.

It is the base of the other systems. Every other system moves items and reads them, and none of them says anew what an item is. This system needs none of them: its rules are told without a station, a line or a fight.

Design goals:

- **An item is always somewhere a player can see.** Nothing vanishes into a machine or a menu.
- **The same questions for every place,** answered by its owner: how much fits, what fits, whether a clock runs, who puts in and takes out, and what becomes of the contents when the place goes.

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
| Inventory | A place that holds units and belongs to one owner: one or more groups of slots | [M_Inventory › Inventories](M_Inventory.md#inventories) |
| Slot | The place of one stack. A group of slots has a slot count | [M_Inventory › Slots](M_Inventory.md#slots) |
| Item filter | Which items a group of slots takes | [M_Inventory › Item Filter](M_Inventory.md#item-filter) |
| Scene inventory | The inventory of a scene: every unit that lies loose in it | [M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory) |

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Item](M_Item.md) | What an item is, the unit it is counted in and the stack equal units lie in; material states and material containers | Draft |
| [M_Item_Conditions](M_Item_Conditions.md) | The four material conditions, the clock of what does not last and of a stack, and the mishaps | Draft |
| [M_Inventory](M_Inventory.md) | What an inventory is: its groups of slots, their slot count and item filter, the scene inventory, and how a unit moves | Draft |
| [M_Inventory_Player](M_Inventory_Player.md) | The player inventory: weapon slots and backpack, and how units get in and out | Draft |

## Interactions

A unit of an item ([M_Item](M_Item.md)) is always in one inventory ([M_Inventory](M_Inventory.md)), alone or in a stack. The clock of a stack ([M_Item_Conditions](M_Item_Conditions.md)) runs or stops by the inventory it lies in, and the material state of a unit decides what it sits in there ([M_Inventory_Player](M_Inventory_Player.md)). What is left when a clock runs out can be in another state: a paste that set is a lump, and a frozen block that thawed is a liquid again.

## Shared State

- **State, conditions and clock of every unit** (owned by [M_Item](M_Item.md) and [M_Item_Conditions](M_Item_Conditions.md)), read by everything that takes a unit and by every inventory it lies in.
- **Where every unit is** (owned by [M_Inventory](M_Inventory.md)), read by everything that moves a unit.
- **Backpack and weapon slots** (owned by [M_Inventory_Player](M_Inventory_Player.md)), read by everything that takes a unit from a player or gives one.

## Every Inventory

The game has seven inventories. Each is described by the doc of what owns it: the slot count and the item filter of each of its groups, and what its owner adds ([M_Inventory › Inventories](M_Inventory.md#inventories)). This list only shows where. Two of them are back; each of the others returns with the system that owns it ([Waits for Later Steps](#waits-for-later-steps)).

| Inventory | Belongs to | Its groups of slots | Described in |
| --- | --- | --- | --- |
| Scene inventory | A scene: the hall, a void room, a realm | None: it takes any unit and is never full | [M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory) |
| Player inventory | A player | Weapon slots, backpack | [M_Inventory_Player](M_Inventory_Player.md) |
| Mob inventory | A mob | Loot slots: what the mob drops when it dies | Waits for Combat: [_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md) |
| Node inventory | A resource node | Yield slots: what the node gives while it is harvested | Waits for Exploration: [M_Harvesting](../Exploration/M_Harvesting.md) |
| Workstation inventory | A station | Input slots, output slots, fuel slots | Waits for Processing: [M_Material_Processing › The Workstation Inventory](../Processing/M_Material_Processing.md#the-workstation-inventory) |
| Storage inventory | A store | Storage slots | Waits for Storage: [M_Material_Storage](../Processing/M_Material_Storage.md) |
| Transport inventory | A pixie or a nixie, as a pixie inventory or a nixie inventory | Cargo slots: what is on its way | Waits for Processing: [M_Material_Transport](../Processing/M_Material_Transport.md) |

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). What each mechanic waits for is in its own doc.

- **Five of the seven inventories,** each with the system the table of [Every Inventory](#every-inventory) names. Their slot counts on `master` were set for one unit in a slot and get new values when they return.

## Open Questions

- Six props hold units, and their docs do not say yet which of the seven inventories each has: the Assembly Bench, the Weapon Rack, the receiving baskets beside the doors, the shelves of the hall, the Outgoing Tube of the mailbox and the Aether Chute. Each is answered when its prop returns.

---
id: _Inventory_System
type: system
status: Draft
---

# Inventory System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Overview

This system says what an item is and where an item can be. Everything the team gathers, makes and delivers is an item, and wherever a unit of it is, it is in an inventory: a player's backpack, the slots of a station, a storage, a pixie on its way, or loose in a scene.

It is the base of the other systems. Every other system moves items and reads them, and none of them says anew what an item is. This system needs none of them: its rules are told without a station, a line or a fight.

Design goals:

- **An item is always somewhere a player can see.** Nothing vanishes into a machine or a menu.
- **The same questions for every place,** answered by its owner: how much fits, what fits, whether a clock runs, who puts in and takes out, and what becomes of the contents when the place goes.

## Basic Concepts

| Concept | What it is | Told in |
| --- | --- | --- |
| Item | Anything an inventory can hold: a material, a component, a weapon, a helper or a catalyst | [M_Item › Items](M_Item.md#items) |
| Unit | One piece of an item, whatever the item is: one ingot, one Blade, one pixie. Recipes and stacks count in units | [M_Item › Units](M_Item.md#units) |
| Stack | A number of equal units that lie together in one slot, up to the stack size of their item | [M_Item › Stacks](M_Item.md#stacks) |
| Material State | What a material is. A state is Shaped or Shapeless, and Flame is neither | [M_Item › Material States](M_Item.md#material-states) |
| Material Container | What a unit of a material that is not a solid is kept in and carried in. A vessel is a container too, one that is only for carrying | [M_Item › Material Containers](M_Item.md#material-containers) |
| Material Condition | Something laid on a material on top of its state: Hot, Cold, Charged or Sealed | [M_Item_Conditions › Material Conditions](M_Item_Conditions.md#material-conditions) |
| Clock | The time a unit has left before it fades, sets, thins out or dies | [M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks) |
| Inventory | A place with one purpose that holds units: a slot count and an item filter. An owner can have several | [M_Inventory › Inventories](M_Inventory.md#inventories) |
| Slot | The place of one stack. An inventory has a slot count | [M_Inventory › Slots](M_Inventory.md#slots) |
| Item filter | Which items an inventory takes | [M_Inventory › Item Filter](M_Inventory.md#item-filter) |
| Scene inventory | The inventory of a scene: every unit that lies loose in it | [M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory) |

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Item](M_Item.md) | What an item is, the unit it is counted in and the stack equal units lie in; material states and material containers | Draft |
| [M_Item_Conditions](M_Item_Conditions.md) | The four material conditions, the clock of what does not last and of a stack, and the mishaps | Draft |
| [M_Inventory](M_Inventory.md) | What an inventory is: its slots and item filter, the scene inventory, and how a unit moves | Draft |
| [M_Inventory_Player](M_Inventory_Player.md) | The two inventories of a player, the weapon slots and the backpack, and how units get in and out | Draft |
| [M_Material_Storage](M_Material_Storage.md) | The five storages where materials wait in the workshop: what each takes, and how it is filled and emptied | Draft |

## Interactions

A unit of an item ([M_Item](M_Item.md)) is always in one inventory ([M_Inventory](M_Inventory.md)), alone or in a stack. The clock of a stack ([M_Item_Conditions](M_Item_Conditions.md)) runs or stops by the inventory it lies in, and the material state of a unit decides what it sits in there ([M_Inventory_Player](M_Inventory_Player.md)) and which storage takes it ([M_Material_Storage](M_Material_Storage.md)). What is left when a clock runs out can be in another state: a paste that set is a lump, and a frozen block that thawed is a liquid again.

## Shared State

- **State, conditions and clock of every unit** (owned by [M_Item](M_Item.md) and [M_Item_Conditions](M_Item_Conditions.md)), read by everything that takes a unit and by every inventory it lies in.
- **Where every unit is** (owned by [M_Inventory](M_Inventory.md)), read by everything that moves a unit.
- **Backpack and weapon slots** (owned by [M_Inventory_Player](M_Inventory_Player.md)), read by everything that takes a unit from a player or gives one.
- **What lies in a storage** (owned by [M_Material_Storage](M_Material_Storage.md)), read by every player who stands in front of it.

## Every Inventory

An inventory works the same wherever it is ([M_Inventory › Inventories](M_Inventory.md#inventories)). What differs is who has which. Each is described by the doc of its owner: its slot count, its item filter and what the owner adds. This list only shows where. The inventories of mobs and nodes are not back yet; each returns with the system that owns it ([Waits for Later Steps](#waits-for-later-steps)).

| Owner | Its inventories | Described in |
| --- | --- | --- |
| A scene: the hall, a void room, a realm | The scene inventory, which has no slots: it takes any unit and is never full | [M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory) |
| A player | Weapon slots, backpack | [M_Inventory_Player](M_Inventory_Player.md) |
| A storage | Its slots | [M_Material_Storage](M_Material_Storage.md) |
| A mob | Loot: what the mob drops when it dies | Waits for Combat: [_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md) |
| A resource node | Yield: what the node gives while it is harvested | Waits for Exploration: [M_Harvesting](../Exploration/M_Harvesting.md) |
| A station | Input, output, fuel; its leftover tray holds what is left over | [M_Material_Processing › What a Station Holds](../Processing/M_Material_Processing.md#what-a-station-holds) |
| A station or a storage | A place for an imp; perches for pixies and nixies | [M_Helpers](../Transport/M_Helpers.md), [M_Material_Transport › Perches](../Transport/M_Material_Transport.md#perches) |
| A pixie or a nixie that sits on a perch | Cargo: what is on its way | [M_Material_Transport › What Is Sent, and When](../Transport/M_Material_Transport.md#what-is-sent-and-when) |

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). What each mechanic waits for is in its own doc.

- **The inventories of mobs and nodes,** each with the system the table of [Every Inventory](#every-inventory) names. Their slot counts on `master` were set for one unit in a slot and get new values when they return.

## Open Questions

- Five props hold units, and their docs do not say yet which inventories each has: the Assembly Bench, the Weapon Rack, the receiving baskets beside the doors, the shelves of the hall and the Aether Chute. Each is answered when its prop returns.

---
id: _Inventory_System
type: system
status: Draft
---

# Inventory System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Overview

This system says what an item is and where an item can be. Everything the team gathers, makes and delivers is an item, and wherever an item is, it is in an inventory: a player's backpack, a station's buffer, a store, a wisp in the air, the floor of a room.

It is the base of the other systems. Every other system moves items and reads them, and none of them says anew what an item is. This system needs none of them: its rules are told without a station, a line or a fight.

Design goals:

- **An item is always somewhere a player can see.** Nothing vanishes into a machine or a menu.
- **The same questions for every place.** How much fits, what fits, whether a clock runs and what becomes of the contents when the place goes are asked of every inventory, and answered by its owner.

## Basic Concepts

| Concept | What it is | Told in |
| --- | --- | --- |
| Item | Anything an inventory can hold: a material, a component, a weapon, a helper, a letter or a catalyst | [M_Item › Items](M_Item.md#items) |
| Unit | One piece of an item, whatever the item is: one ingot, one Blade, one pixie. Recipes and slots count in units | [M_Item › Units](M_Item.md#units) |
| Material State | What a material is. A state is Shaped or Shapeless, and Flame is neither | [M_Item › Material States](M_Item.md#material-states) |
| Material Container | What a unit of a material that is not a solid is kept in and carried in. A vessel is a container too, one that is only for carrying | [M_Item › Material Containers](M_Item.md#material-containers) |
| Material Condition | Something laid on a material on top of its state: Hot, Cold, Charged or Sealed | [M_Item_Conditions › Material Conditions](M_Item_Conditions.md#material-conditions) |
| Clock | The time a unit has left before it fades, sets, thins out or dies | [M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks) |
| Inventory | A place that holds items: a number of slots with a filter | [M_Inventory › Inventories](M_Inventory.md#inventories) |
| Slot | The place of one unit in an inventory | [M_Inventory › Slots](M_Inventory.md#slots) |
| Item filter | Which items an inventory takes | [M_Inventory › Item Filter](M_Inventory.md#item-filter) |
| Floor | The inventory of a room: every item that lies loose in it | [M_Inventory › The Floor](M_Inventory.md#the-floor) |

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Item](M_Item.md) | What an item is, the unit it is counted in and the rules for every unit; material states and material containers | Draft |
| [M_Item_Conditions](M_Item_Conditions.md) | The four material conditions, the clock of what does not last, and the mishaps | Draft |
| [M_Inventory](M_Inventory.md) | What an inventory is: its slots and its item filter, the floor, and how an item moves from one inventory to another | Draft |
| [M_Inventory_Player](M_Inventory_Player.md) | The inventories of a player: weapon slots and backpack, and how items get in and out | Draft |

## Interactions

An item ([M_Item](M_Item.md)) is always in one inventory ([M_Inventory](M_Inventory.md)). The clock of a unit ([M_Item_Conditions](M_Item_Conditions.md)) runs or stops by the inventory the unit lies in, and the state of a unit decides what it takes a slot of the backpack in ([M_Inventory_Player](M_Inventory_Player.md)).

## Shared State

- **State, conditions and clock of every unit** (owned by [M_Item](M_Item.md) and [M_Item_Conditions](M_Item_Conditions.md)), read by everything that takes a unit and by every inventory it lies in.
- **Where every item is** (owned by [M_Inventory](M_Inventory.md)), read by everything that moves an item.
- **Backpack and weapon slots** (owned by [M_Inventory_Player](M_Inventory_Player.md)), read by everything that takes an item from a player or gives one.

## Every Inventory

Each inventory is described by the doc of what owns it: its slot count, its item filter and what its owner adds ([M_Inventory › Inventories](M_Inventory.md#inventories)). This list only shows where.

| Inventory | Belongs to | Described in |
| --- | --- | --- |
| Weapon slots | A player | [M_Inventory_Player › Weapon Slots](M_Inventory_Player.md#weapon-slots) |
| Backpack | A player | [M_Inventory_Player › The Backpack](M_Inventory_Player.md#the-backpack) |
| Floor | A room | [M_Inventory › The Floor](M_Inventory.md#the-floor) |
| Input buffer, the running job | A station | [M_Resource_Processing › Buffers](../Processing/M_Resource_Processing.md#buffers) |
| Product output, leftover tray | A station | [M_Resource_Processing › Outputs](../Processing/M_Resource_Processing.md#outputs) |
| Hearth | A station with a fire | [M_Resource_Processing › Fires](../Processing/M_Resource_Processing.md#fires) |
| Place of an imp | A station | [M_Resource_Processing › Imps](../Processing/M_Resource_Processing.md#imps) |
| Output slots | A station or a store | [M_Resource_Processing › Slots](../Processing/M_Resource_Processing.md#slots) |
| Store | The team's floor | [M_Material_Storage](../Processing/M_Material_Storage.md) |
| Wisp | A pixie's line | [M_Material_Transport › Wisps](../Processing/M_Material_Transport.md#wisps) |
| Stream | A nixie's line | [M_Material_Transport › The Stream](../Processing/M_Material_Transport.md#the-stream) |

Not described as inventories yet: the Assembly Bench, the Weapon Rack and the receiving baskets beside the doors. Their docs do not say these things about them.

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md)

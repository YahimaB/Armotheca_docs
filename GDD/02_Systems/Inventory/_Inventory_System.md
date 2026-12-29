---
id: _Inventory_System
type: system
status: Draft
---

# Inventory System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Inventory](../../06_Balancing/Inventory.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Overview

This system says what an item is and where an item can be. An item is a unit of a material in some state, with its conditions and its clock, or a component, a weapon, a helper or a letter. Wherever it is, it is in an inventory: a player's hands, a station's buffer, a store, a wisp in the air, the floor of a room.

Every other system moves items and reads them, and none of them says anew what an item is. The factory of [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md) and the cargo of [F03_Expeditions](../../01_Features/F03_Expeditions.md) rely on it.

Design goals:

- **An item is always somewhere a player can see.** Nothing vanishes into a machine or a menu.
- **One set of rules for every place.** Whether a clock runs, what fits, and what happens to the contents when the place goes are answered once.

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Material_States](M_Material_States.md) | What a unit of material is: its state and container, the four conditions, its clock and its mishaps | Draft |
| [M_Inventory](M_Inventory.md) | What an inventory is, the list of all of them, the floor, and how an item moves from one to another | Draft |
| [M_Carry_Model](M_Carry_Model.md) | The inventories of a player: hands, weapon slots, backpack and vessels | Draft |
| [M_Material_Storage](M_Material_Storage.md) | The inventories the team builds: the stores | Draft |

The inventories of a station and the lines between them belong to [_Processing_System](../Processing/_Processing_System.md).

## Interactions

[M_Material_States](M_Material_States.md) says what a unit is and what time does to it. [M_Inventory](M_Inventory.md) says where it can be, and gives for each place whether its clock runs there. [M_Carry_Model](M_Carry_Model.md) and [M_Material_Storage](M_Material_Storage.md) describe two families of inventories in full; stations and lines are described in Processing and listed in M_Inventory.

## Shared State

- **State, conditions and clock of every unit** (owned by [M_Material_States](M_Material_States.md)), read by the stations that take it and by every inventory it lies in.
- **Where every item is** (owned by [M_Inventory](M_Inventory.md)), read by everything that moves an item: hands, stations, wisps and streams.
- **Hands** (owned by [M_Carry_Model](M_Carry_Model.md)), read by every interaction, by attacks and by roll.

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md)

---
id: _Processing_System
type: system
status: Draft
---

# Processing System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Processing](../../06_Balancing/Processing.md) · **Technical:** [_Processing_Module](../../../Technical_Design/Processing/_Processing_Module.md)

## Overview

Raw materials from expeditions cannot go straight onto a weapon. They pass through chains of stations, and materials in new states and conditions have to be carried, stored and kept from fading along the way. Hands make quality and helpers make quantity ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)); on this branch there are only hands so far ([Waits for Later Steps](#waits-for-later-steps)).

Design goals:

- **A station is read at a glance.** Its kind says how it works, and what lies on it says what it does.
- **Old products feed new ones,** so no station is ever finished with.
- **Two things make a chain hard:** time, because some materials do not last, and place, because they have to get from one station to the next while they do.

References for the chains: *Factorio* and *Satisfactory* (old products feed new ones, every step a new logistics problem), *Alchemy Factory* (a fantasy factory whose stations are read at a glance).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Material_Processing](M_Material_Processing.md) | What a station does with what lies on it, and what it needs to run: kinds, stands, works and recipes, its inventories, jobs, leftovers and fires | Draft |
| [M_Processing_Mini_Game](M_Processing_Mini_Game.md) | The strikes a component is made in, which set its Quality | Draft |

What a unit of material is, its state, its conditions and its clock, what an inventory is and where materials wait between two stations are told in [_Inventory_System](../Inventory/_Inventory_System.md).

### Look It Up

| Question | Where |
| --- | --- |
| Which stations are there, and what does each make? | [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations) |
| What is a material made from? | [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials) |
| How long does a station take, who works it, which fire has it? | [Processing › Stations](../../06_Balancing/Processing.md#stations) |
| Which stand lays a condition? | [M_Material_Processing › Which Stand Lays What](M_Material_Processing.md#which-stand-lays-what) |
| How long does a condition, a paste or a molten metal last? | [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks) |
| Which operations does no station do yet? | [Operation_Pool](../../00_Overview/Operation_Pool.md) |

## Interactions

A material comes to a station out of a player's backpack, and the product goes back into it ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)), and waits in a storage between two stations ([M_Material_Storage](../Inventory/M_Material_Storage.md)). Its clock says how far it can go ([M_Item_Conditions](../Inventory/M_Item_Conditions.md)). A station is used with the three inputs of every target, and working one is a hold ([_Interaction_System](../Interaction/_Interaction_System.md)). Which stations stand, and where, is the team's choice ([M_Station_Building](../Building/M_Station_Building.md)). The chains end in components, which become weapons, and in the materials of modifiers ([_Crafting_System](../Crafting/_Crafting_System.md)).

### When Something Stops

What a station says when it stands still ([UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md)), and where the rule is. The first reason that holds is told. A fire comes before missing units, because it takes longest to put right.

| Reason | Where the rule is |
| --- | --- |
| Its output is full, or another product still lies there | [Product](M_Material_Processing.md#product) |
| Its leftover tray is full | [Leftovers](M_Material_Processing.md#leftovers) |
| Its fire is out | [A Hearth That Runs Empty](M_Material_Processing.md#a-hearth-that-runs-empty) |
| Units are missing | [A Job](M_Material_Processing.md#a-job) |
| The component carries two other modifiers, or this one already | [M_Weapon_Modifiers › Working One In](../Crafting/M_Weapon_Modifiers.md#working-one-in) |
| It wants hands | [Alone or by Hand](M_Material_Processing.md#alone-or-by-hand) |

A unit that lies on the floor beside a station has set or faded while it waited ([What a Station Holds](M_Material_Processing.md#what-a-station-holds)), or the station was set to another work ([One Work at a Time](M_Material_Processing.md#one-work-at-a-time)).

## Shared State

- **State, conditions and clock of every unit** (owned by [_Inventory_System](../Inventory/_Inventory_System.md)), read by the stations.
- **What lies in a station and the work it is set to** (owned by [M_Material_Processing](M_Material_Processing.md)), read by every player who stands in front of it.
- **Whether a station's fire burns** (owned by [M_Material_Processing › Fires](M_Material_Processing.md#fires)), read by the station and by whoever wants an ember.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Options](../../05_UI/Screens/UI_Options.md), [UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md), [UI_Timing_Bar](../../05_UI/Hud/UI_Timing_Bar.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). What the stations wait for: [M_Material_Processing › Waits](M_Material_Processing.md#waits-for-later-steps).

- **`M_Material_Transport`:** how a unit gets from one place to another without a player, by pixies with their wisps and nixies with their streams. With Transport.

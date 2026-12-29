---
id: _Processing_System
type: system
status: Draft
---

# Processing System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Processing](../../06_Balancing/Processing.md) · **Technical:** [_Processing_Module](../../../Technical_Design/Processing/_Processing_Module.md), and [_Automation_Module](../../../Technical_Design/Automation/_Automation_Module.md) for carrying and building

## Overview

Raw materials from expeditions cannot go straight onto a weapon. They pass through chains of stations, and almost every tier of the technology tree brings a new state or condition of matter that has to be moved, kept and kept alive along the chain. Hands make quality and helpers make quantity ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)). Three helpers take work off the hands: an [imp](M_Material_Processing.md#imps) works a station, a [pixie](M_Material_Transport.md#pixies) sends solids and filled containers through the air as wisps, and a [nixie](M_Material_Transport.md#nixies) sends what flows as a stream. Stations use the common interaction model: loading and unloading are instant interactions, working a station is a continuous interaction ([_Interaction_System](../Interaction/_Interaction_System.md)). Purpose and experience goals are in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md).

References for the chains: *Factorio* and *Satisfactory* (old products feed new ones, every tier a new logistics problem), *Alchemy Factory* (a fantasy factory whose stations are read at a glance).

## Mechanics

In the order to read them.

| ID | Summary | Status |
| --- | --- | --- |
| [M_Material_Processing](M_Material_Processing.md) | What a station does with what lies on it, and what it needs to run: kinds, stands, works, the workstation inventory with its input, output and fuel slots, helpers and components | Draft |
| [M_Station_Building](M_Station_Building.md) | How the team builds and arranges its floor on a grid | Draft |
| [M_Material_Transport](M_Material_Transport.md) | How a unit gets from one place to another without a player: pixies with their wisps and nixies with their streams | Draft |
| [M_Material_Storage](M_Material_Storage.md) | Where a material waits between two lines: the stores | Draft |
| [M_Processing_Mini_Game](M_Processing_Mini_Game.md) | Optional timing that sets a component's Quality | Draft |

What a unit of material is, its state, its conditions and its clock, and what an inventory is are told in [_Inventory_System](../Inventory/_Inventory_System.md). Three of the inventories are described here, each in the mechanic it belongs to: the [workstation inventory](M_Material_Processing.md#the-workstation-inventory), the [storage inventory](M_Material_Storage.md#what-a-store-holds) and the [transport inventory](M_Material_Transport.md#the-transport-inventory) of a pixie or a nixie.

### Look It Up

| Question | Where |
| --- | --- |
| Which stations are there, and what does each make? | [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree) |
| What is a material made from? | [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials) |
| How long does a station take, who works it, how many slots and perches has it? | [Processing › Stations](../../06_Balancing/Processing.md#stations) |
| What does a station cost to build? | [Processing › Station Building](../../06_Balancing/Processing.md#station-building) |
| Which stand lays a condition? | [M_Material_Processing › Stands That Lay a Condition](M_Material_Processing.md#stands-that-lay-a-condition) |
| Which container has a state? | [M_Item › Shaped](../Inventory/M_Item.md#shaped) |
| Which store holds it, and how much? | [M_Material_Storage › What a Store Holds](M_Material_Storage.md#what-a-store-holds), [Processing › Storage](../../06_Balancing/Processing.md#storage) |
| How long does a condition, a paste or a molten metal last? | [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks) |
| How fast and how far does a line carry? | [Processing › Transport](../../06_Balancing/Processing.md#transport) |
| What does a player carry a material in? | [M_Item › Containers](../Inventory/M_Item.md#containers) and [Vessels](../Inventory/M_Item.md#vessels) |
| Which operations does no station do yet? | [Operation_Pool](../../00_Overview/Operation_Pool.md) |

## Interactions

```mermaid
flowchart LR
    Research[M_Research] -->|unlocks a station| Building[M_Station_Building]
    Building -->|the station stands| Stations[M_Material_Processing]
    Building -->|the store stands| Storage
    States[M_Item and M_Item_Conditions] -->|what a unit is and how long it lasts| Stations
    States -->|Shaped or Shapeless| Transport
    States -->|which store holds it| Storage
    Stations -->|a unit in an output slot| Transport[M_Material_Transport]
    Transport -->|a unit in an input slot| Stations
    Transport <-->|a unit in a storage slot| Storage[M_Material_Storage]
    Stations -->|a component made by hand| MiniGame[M_Processing_Mini_Game]
    Stations -->|materials and components| Crafting[M_Assembly and M_Weapon_Modifiers]
```

[M_Research](../Progression/M_Research.md) unlocks a station, and the team builds it. Units go from station to station along lines and can wait in a store on the way. [M_Processing_Mini_Game](M_Processing_Mini_Game.md) sets Quality where a player makes a component by hand. The materials feed [M_Assembly](../Crafting/M_Assembly.md) and [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).

### When Something Stops

| What the player sees | Where the rule is |
| --- | --- |
| A station stands still with everything on it | Its last product still lies on it ([Product and Tray](M_Material_Processing.md#product-and-tray)), it wants hands ([Hands and Helpers](M_Material_Processing.md#hands-and-helpers)), its fire is out ([A Hearth That Runs Empty](M_Material_Processing.md#a-hearth-that-runs-empty)), or its leftover tray is full ([Leftovers](M_Material_Processing.md#leftovers)) |
| A line has turned to the colour for "danger" | [A Line That Stops](M_Material_Transport.md#a-line-that-stops) |
| A pixie or a nixie sends nothing, though a unit lies on its output | Its target is full ([Wisps](M_Material_Transport.md#wisps), [The Stream](M_Material_Transport.md#the-stream)), or the unit can set or fade and its job cannot start yet ([Units That Can Set or Fade](M_Material_Processing.md#units-that-can-set-or-fade)) |
| A unit lies on the floor beside a station | It set or faded while it waited ([Units That Can Set or Fade](M_Material_Processing.md#units-that-can-set-or-fade)), the station was set to another work ([A Change of Work](M_Material_Processing.md#a-change-of-work)), or the target of a wisp or a stream was gone ([M_Material_Transport › Edge Cases](M_Material_Transport.md#edge-cases)) |
| A lump, a pile, a material that lost its condition | [Mishaps](../Inventory/M_Item_Conditions.md#mishaps) |
| A unit of Blasting Powder shows that it is about to burst | [Blasting Powder Beside a Fire](M_Material_Processing.md#blasting-powder-beside-a-fire) |

## Shared State

- **Component Quality** (set by M_Processing_Mini_Game, read by [M_Quality](../Crafting/M_Quality.md)).
- **State, conditions and clock of every unit** (owned by [_Inventory_System](../Inventory/_Inventory_System.md)), read by the stations, the stores and the lines.
- **What is in a workstation inventory and in a storage inventory** (owned by [M_Material_Processing](M_Material_Processing.md#the-workstation-inventory) and [M_Material_Storage](M_Material_Storage.md#what-a-store-holds)), read by the lines, which need a unit to send and room at the target.
- **The work a station is set to** (owned by [M_Material_Processing](M_Material_Processing.md)), read by wisps and streams, which bring only what that work takes.
- **Whether a station's fire burns** (owned by [M_Material_Processing › Fires](M_Material_Processing.md#fires)), read by the station and by its neighbours.
- **What stands where on the grid** (owned by [M_Station_Building](M_Station_Building.md)), read by lines and by neighbours.
- **Researched stations** (owned by [M_Research](../Progression/M_Research.md)), read by the building menu.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Station_Output](../../05_UI/Screens/UI_Station_Output.md). Mini-game displays: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

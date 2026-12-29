---
id: M_Material_Storage
type: mechanic
system: Inventory
status: Draft
---

# Material Storage (Stores)

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Interaction_Module › Stores](../../../Technical_Design/Interaction/_Interaction_Module.md#stores)

## Summary

Where a material waits when no station works on it: a store holds units of one material between two lines. The container some states are kept in: [M_Material_States › Containers](M_Material_States.md#containers).

**Contents:** [Stores](#stores) · [What a Store Holds](#what-a-store-holds) · [Taking From a Store](#taking-from-a-store)

## Stores

A store is where units of one material wait between two lines. It is an inventory the team builds ([M_Inventory](M_Inventory.md)): it stands on the grid like a station, but it does no work.

### Why Stores Matter

- **A store evens a chain out.** A fast station fills it, a slow one empties it, and neither has to wait for the other.
- **A store spreads one product.** It has more places for pixies and nixies than a station, so many lines can start at it.
- **A store keeps what would spoil while it lies about** ([What a Store Holds](#what-a-store-holds)).

### Where Stores Come From

Stores come with their state. They need no research of their own: the first station that makes a state brings what stores it. How they are built: [M_Station_Building › Building](../Processing/M_Station_Building.md#building).

## What a Store Holds

A store holds one material, the one put into it first, until it is empty again.

| Store | Holds |
| --- | --- |
| Rack | Solids; also filled Jars |
| Raw Shelf | Raws; far more than a Rack |
| Lidded Pot | Pastes |
| Bin | Powders |
| Tank | Liquids and essences |

Nothing stores molten metal.

A store keeps a material from setting or spilling, but not from fading ([M_Material_States › Clocks](M_Material_States.md#clocks)).

## Taking From a Store

A store has one output, with slots like a station's: one for each pixie or nixie that sits on it ([M_Resource_Processing › Slots](../Processing/M_Resource_Processing.md#slots)). How many: [Inventory › Storage](../../06_Balancing/Inventory.md#storage). A player takes from a store and puts into it by hand, as at a station.

## Player Input

Taking a unit from a store and putting one into it are instant interactions ([M_Carry_Model › Vessels](M_Carry_Model.md#vessels)).

## Tunable Parameters

Values: [Inventory › Storage](../../06_Balancing/Inventory.md#storage)

| Parameter | Meaning |
| --- | --- |
| Store size | How many units a Raw Shelf, Rack, Lidded Pot, Bin and Tank hold |
| Output slots of a store | How many pixies or nixies sit on a store |

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): stores beside the stations.

## Dependencies

- [M_Material_States](M_Material_States.md): the states and their containers, and the clocks a store does or does not hold up.
- [M_Material_Transport](../Processing/M_Material_Transport.md): the pixies and nixies that sit on a store and fill it.
- [M_Station_Building](../Processing/M_Station_Building.md): the grid that stores stand on.
- [M_Carry_Model](M_Carry_Model.md): what a player holds a material in.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

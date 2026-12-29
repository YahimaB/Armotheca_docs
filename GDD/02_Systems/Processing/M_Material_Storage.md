---
id: M_Material_Storage
type: mechanic
system: Processing
status: Draft
---

# Material Storage (Stores)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Interaction_Module › Stores](../../../Technical_Design/Interaction/_Interaction_Module.md#stores)

## Summary

Where a material waits when no station works on it: a store holds units of one material between two lines. The container some states are kept in: [M_Item › Containers](../Inventory/M_Item.md#containers).

**Contents:** [Stores](#stores) · [What a Store Holds](#what-a-store-holds) · [Taking From a Store](#taking-from-a-store)

## Stores

A store is where units of one material wait between two lines. It is an inventory the team builds ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)): it stands on the grid like a station, but it does no work.

### Why Stores Matter

- **A store evens a chain out.** A fast station fills it, a slow one empties it, and neither has to wait for the other.
- **A store spreads one product.** It has more places for pixies and nixies than a station, so many lines can start at it.
- **A store keeps what would spoil while it lies about** ([What a Store Holds](#what-a-store-holds)).

### Where Stores Come From

Stores come with their state. They need no research of their own: the first station that makes a state brings what stores it. How they are built: [M_Station_Building › Building](M_Station_Building.md#building).

## What a Store Holds

A store holds one material, the one put into it first, until it is empty again. How many units: [Processing › Storage](../../06_Balancing/Processing.md#storage).

| Store | Holds |
| --- | --- |
| Rack | Solids; also filled Jars |
| Raw Shelf | Raws; far more than a Rack |
| Lidded Pot | Pastes |
| Bin | Powders |
| Tank | Liquids and essences |

- **Nothing stores molten metal.** It goes straight into its next job, or it sets.
- **Nothing sets or spills in a store.** A paste does not set in a Lidded Pot, and its clock starts anew when it is taken out.
- **Fading goes on.** No store holds up a condition that fades ([M_Item_Conditions › Clocks](../Inventory/M_Item_Conditions.md#clocks)).

## Taking From a Store

Players, wisps and streams put units into a store, and players, pixies and nixies take them out, as at a station. A store has one output, with slots like a station's: one for each pixie or nixie that sits on it ([M_Resource_Processing › Slots](M_Resource_Processing.md#slots)). A player takes from it without a slot.

## Player Input

A press at a store takes one unit into the backpack. A hold gives the store as many units from the backpack as it has room for: being filled is the job of a store ([M_Targeting › The Three Inputs](../Interaction/M_Targeting.md#the-three-inputs)). A press gives one unit only where there is nothing to take: at an empty store, or with a full backpack ([M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting)).

## Tunable Parameters

Values: [Processing › Storage](../../06_Balancing/Processing.md#storage)

| Parameter | Meaning |
| --- | --- |
| Store size | How many units a Raw Shelf, Rack, Lidded Pot, Bin and Tank hold |
| Output slots of a store | How many pixies or nixies sit on a store |

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): stores beside the stations.

## Dependencies

- [M_Item](../Inventory/M_Item.md): the states and their containers.
- [M_Item_Conditions](../Inventory/M_Item_Conditions.md): the clocks a store does or does not hold up.
- [M_Inventory](../Inventory/M_Inventory.md): the rules a store follows as an inventory.
- [M_Material_Transport](M_Material_Transport.md): the pixies and nixies that sit on a store and fill it.
- [M_Station_Building](M_Station_Building.md): the grid that stores stand on.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- A store that is taken down while it holds units: do they drop to the floor, or is it refused until the store is empty?

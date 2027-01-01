---
id: Building
type: balancing
system: Building
status: Draft
---

# Building Balancing

> **System:** [_Building_System](../02_Systems/Building/_Building_System.md)

Values marked `*` are initial values not yet validated by playtest.

**Contents:** [Price and Size](#price-and-size) · [The Floor](#the-floor) · [Handling](#handling) · [Neighbours](#neighbours)

## Price and Size

Owner: [M_Station_Building](../02_Systems/Building/M_Station_Building.md)

Sizes are width × depth in cells, with the front on the width. What is tall blocks the lines of Tier 2 ([M_Material_Transport › Flight Heights](../02_Systems/Transport/M_Material_Transport.md#flight-heights)). The gold is meant to be what about one to three letters of the first clients pay ([Orders › Clients](Orders.md#clients)).

| Station or storage | Raws | Gold | Size | Tall |
| --- | --- | --- | --- | --- |
| Cinder Kiln | 4 Iron Ore, 4 Bog Oak* |  | 2 × 1* | Yes |
| Emberheart Forge | 4 Iron Ore, 4 Bog Oak* |  | 3 × 2* | Yes |
| Ember Stand | 4 Iron Ore, 4 Bog Oak* |  | 2 × 1* |  |
| Rune Anvil | 4 Iron Ore, 4 Bog Oak* |  | 2 × 1* |  |
| Carving Spindle | 4 Iron Ore, 4 Bog Oak* |  | 2 × 1* |  |
| Bramble Vat | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 1* |  |
| Whirling Cauldron | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 2* |  |
| Essence Extractor | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 1* |  |
| Drawing Eye | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 1* |  |
| Rivet Stamp | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 1* |  |
| Spirit Stand | 4 Iron Ore, 2 Thorned Pelt* | 100* | 2 × 1* |  |
| Mingling Crucible | 4 Obsidian, 2 Brimstone* | 200* | 3 × 2* | Yes |
| Casting Bed | 4 Obsidian, 2 Brimstone* | 200* | 2 × 1* |  |
| Grinding Maw | 4 Obsidian, 2 Brimstone* | 200* | 2 × 1* |  |
| Transmutation Circle | 4 Quartz, 2 Brimstone* | 300* | 2 × 2* |  |
| Raw Shelf |  |  | 2 × 1* |  |
| Rack |  |  | 2 × 1* |  |
| Lidded Pot |  |  | 2 × 1* |  |
| Bin |  |  | 2 × 1* |  |
| Tank |  |  | 2 × 1* |  |

## The Floor

Owner: [M_Station_Building › The Grid](../02_Systems/Building/M_Station_Building.md#the-grid)

| Parameter | Value | Notes |
| --- | --- | --- |
| Cell | 1 × 1 m* |  |
| Floor of the workshop | 24 × 20 cells* | Around the assembly bench |
| Kept free around the assembly bench | 8 × 8 cells* |  |
| Kept free as lanes | 6 cells wide* | Two, which cross at the bench, from edge to edge |

## Handling

Owner: [M_Station_Building](../02_Systems/Building/M_Station_Building.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Farthest from the player | 4 m* | To the nearest cell that is covered |
| Taking down | 1 s* |  |

## Neighbours

Owner: [M_Station_Building › Neighbours](../02_Systems/Building/M_Station_Building.md#neighbours)

| Parameter | Value | Notes |
| --- | --- | --- |
| Blasting Powder beside a lit fire | 8 s* | Then it bursts |

## Waits for Later Steps

- **The price and the size of a station that is not in the game yet:** with the station.
- **The floor of a void room:** with Exploration.

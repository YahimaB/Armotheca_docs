---
id: Progression
type: balancing
system: Progression
status: Draft
---

# Progression Balancing

> **System:** [_Progression_System](../02_Systems/Progression/_Progression_System.md)

Values marked `*` are initial values not yet validated by playtest.

**Contents:** [Research](#research) · [Void Merchant](#void-merchant) · [Goods](#goods) · [The Start](#the-start) · [Saving](#saving)

## Research

Owner: [M_Research](../02_Systems/Progression/M_Research.md#pattern-weapons)

| Quality tier of a pattern weapon | Points |
| --- | --- |
| Crude | 0 |
| Standard | 1* |
| Masterwork | 2* |
| Flawless | 4* |

| Tier | Plain modifier | ★ modifier | Station | New work | The whole tier, and places on its rack |
| --- | --- | --- | --- | --- | --- |
| I | 1* | 2* |  |  | 4 |
| II | 1* | 2* | 3* |  | 22 |
| III | 2* | 3* | 4* |  | 19 |
| IV | 2* | 3* | 5* | 2* | 29 |
| V | 3* | 4* | 6* | 3* | 40 |
| VI | 3* | 5* | 7* | 3* | 38 |
| VII | 4* | 6* | 8* | 4* | 50 |
| VIII | 5* | 7* | 9* | 5* | 54 |

- **The stations of Tier I** cost nothing: they are researched from the start.
- **The three tiers that are in the game** cost 45 points together, the whole tree 256.

## Void Merchant

Owner: [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Time until new goods | 10 min* |  |
| Places for parts | 2* |  |
| Places for helpers | 1* |  |
| Pieces of a part or a helper | 1–2* |  |
| Units in a bundle of raws | 3* |  |
| Chance of a discount | 25%* | For each offer |
| Discount | 10, 20, 30 or 50%* | Equally likely. The price is rounded to whole gold |
| Quality of a part | 50* | Standard ([Crafting › Quality Tiers](Crafting.md#quality-tiers)) |

## Goods

Owner: [M_Void_Merchant › The Goods](../02_Systems/Progression/M_Void_Merchant.md#the-goods)

Prices in gold, for one bundle of a raw or for one piece of anything else.

| Goods | Kind | From | Price |
| --- | --- | --- | --- |
| Bog Oak | Raw | Tier I | 30* |
| Iron Ore | Raw | Tier I | 36* |
| Ironwood | Raw | Tier I | 54* |
| Bark | Raw | Tier II | 45* |
| Thorned Pelt | Raw | Tier II | 60* |
| Verdant Essence Core | Raw | Tier II | 75* |
| Ash Wood | Raw | Tier III | 66* |
| Obsidian | Raw | Tier III | 75* |
| Brimstone | Raw | Tier III | 90* |
| Salamander Essence Core | Raw | Tier IV | 120* |
| Ebony | Raw | Tier V | 96* |
| Quartz | Raw | Tier V | 120* |
| Star Metal | Raw | Tier V | 165* |
| Willow | Raw | Tier VII | 120* |
| Glacial Ice-Ore | Raw | Tier VII | 150* |
| Wraith Essence Core | Raw | Tier VII | 150* |
| Sap | Raw | Tier VIII | 120* |
| Void Essence Core | Raw | Tier VIII | 135* |
| Iron Blade | Part | Tier I | 70* |
| Ironwood Hilt | Part | Tier I | 55* |
| Ironwood Short Shaft | Part | Tier II | 55* |
| Ironwood Long Shaft | Part | Tier II | 55* |
| Verdant Core | Part | Tier II | 80* |
| Imp Tier 1 | Helper | Spirit Stand | 120* |
| Pixie Tier 1 | Helper | Spirit Stand | 120* |

- **From** is the tier the team has reached, or the station it has researched ([M_Research › Tiers](../02_Systems/Progression/M_Research.md#tiers)).
- **Raws for a plain sword** cost about 40 gold: one Iron Ore, one Ironwood and a little more than one Bog Oak. The [Adventurers Guild](Orders.md#clients) pays at least 110 for it.
- **Parts:** the cheapest Hilt and Blade together cost 125 gold, about what the Adventurers Guild pays.
- **A weapon of bought parts** is worth one point of research for 125 gold. So a team that does not like to smith can buy its way through Tier II, and no further.
- **A free bundle** is there for a team with less gold than a bundle of each raw of a sword costs without a discount: 120 together.

What the larger backpack costs: [Inventory › Backpack Upgrades](Inventory.md#backpack-upgrades).

## The Start

Owner: [M_Station_Building › The Start](../02_Systems/Building/M_Station_Building.md#the-start)

What lies on the Raw Shelf of a new workshop: raws for about six plain swords.

| Raw | Units |
| --- | --- |
| Iron Ore | 6* |
| Bog Oak | 9* |
| Ironwood | 6* |

## Saving

Owner: [M_Workshop_Save](../02_Systems/Progression/M_Workshop_Save.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Places for workshops | 3 |  |
| Longest time between two saves | 60 s* |  |

## Waits for Later Steps

- **The prices of doors and void rooms,** and the tier from which they are sold: with Exploration.

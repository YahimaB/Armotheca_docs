---
id: Progression
type: balancing
system: Progression
status: Draft
---

# Progression Balancing

> **System:** [_Progression_System](../02_Systems/Progression/_Progression_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Research

Owner: [M_Research](../02_Systems/Progression/M_Research.md)

| Quality tier of a pattern weapon | Points |
| --- | --- |
| Crude | 0: refused |
| Standard | 1* |
| Masterwork | 2* |
| Flawless | 4* |

| Tier | Plain modifier | ★ modifier | Station | New work | The whole tier, and places on its rack |
| --- | --- | --- | --- | --- | --- |
| I | 1* | 2* | Researched at the start | — | 4 |
| II | 1* | 2* | 3* | — | 22 |
| III | 2* | 3* | 4* | — | 19 |
| IV | 2* | 3* | 5* | 2* | 29 |
| V | 3* | 4* | 6* | 3* | 40 |
| VI | 3* | 5* | 7* | 3* | 38 |
| VII | 4* | 6* | 8* | 4* | 50 |
| VIII | 5* | 7* | 9* | 5* | 54 |

A new work costs as much as a plain modifier of its tier. The whole tree costs 256 points: 64 Flawless weapons, 128 Masterwork ones or 256 from the factory.

## Workshop Tiers

Owner: [M_Workshop_Tiers](../02_Systems/Progression/M_Workshop_Tiers.md)

Cut on 2026-12-27, kept for the white-block build. The two reputation thresholds live on as those of the clients ([Orders](Orders.md#client-archetypes)).

| Tier | Upgrade gold | Reputation threshold |
| --- | --- | --- |
| Tier 1: Rustic Forge | — | — |
| Tier 2: Arcane Atelier | 1,500 | 200 |
| Tier 3: Astral Armotheca | 6,000 | 800 |

## Doors

Owner: [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md)

A door's tier is the first one that needs its realm's raws ([_Item_List › Raw Materials](../03_Entities/Items/_Item_List.md#raw-materials)); if a raw moves to another realm, the tier moves with it. The door is for sale once the tier is open.

| Location | Required tier | Gold price |
| --- | --- | --- |
| [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | I · Fire and Iron | Free (owned at start) |
| [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | III · Crucible and Powder | 1,000 |
| [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | V · Charge and Crystal | 2,000 |
| [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | VII · Ice | 2,000 |

## Void Rooms

Owner: [M_Research](../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated)

| Room | Opens | Gold price | Pixies it brings |
| --- | --- | --- | --- |
| First | With the Spirit Stand | Free | 2* |
| Second | With the first room | 1,000* | 1* |
| Third | With the second room | 2,000* | 1* |
| Fourth | With the third room | 3,000* | 1* |

The pixies are Tier 1. The tower has places for more rooms than these four.

## Void Merchant

Owner: [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Time until new goods | 10 min* | Only while the workshop is open |
| Places for ingredients / parts / helpers | 3 / 2 / 1* | |
| Discount chance per offer | 25%* | |
| Discount | 10, 20, 30 or 50%* | Equally likely |
| Ingredients per bundle | 3* | |
| Bundles per offer | 2–4* | |
| Parts per offer | 1–2* | |
| Quality of a part | 50* | Standard ([Crafting](Crafting.md)) |

### Goods

Prices in gold, for one bundle or one piece.

| From tier reached | Ingredients | Parts | Helpers |
| --- | --- | --- | --- |
| I | Bog Oak 30*, Iron Ore 36*, Ironwood 54* | Iron Blade 70*, Ironwood Hilt 55* | — |
| II | Bark 45*, Thorned Pelt 60*, Verdant Essence Core 75* | Ironwood Short Shaft 55*, Ironwood Long Shaft 55*, Verdant Core 80* | Pixie 120*, once the Spirit Stand is researched |
| III | Ash Wood 66*, Obsidian 75*, Brimstone 90* | — | — |
| IV | Salamander Essence Core 120* | — | — |
| V | Ebony 96*, Quartz 120*, Star Metal 165* | — | — |
| VII | Willow 120*, Glacial Ice-Ore 150*, Wraith Essence Core 150* | — | — |
| VIII | Sap 120*, Void Essence Core 135* | — | — |

- **Parts:** the cheapest hilt and blade together cost as much as a letter of the [Adventurers Guild](Orders.md#client-archetypes) pays before multipliers.
- **Pattern weapons from the stall:** a bought Blade and Hilt make a sword worth one point of research for 125 gold. A team that hates smithing can buy its way through Tier II, and no further.
- **Pixie:** about the price of two bought hilts. The team makes pixies itself from a Turned Shaft at the Spirit Stand, so buying one only saves the work.

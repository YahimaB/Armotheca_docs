---
id: Progression
type: balancing
system: Progression
status: Draft
---

# Progression Balancing

> **System:** [_Progression_System](../02_Systems/Progression/_Progression_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Workshop Tiers

Owner: [M_Workshop_Tiers](../02_Systems/Progression/M_Workshop_Tiers.md)

Cut on 2026-12-27, kept for the white-block build. Research costs of the technology tree ([M_Research](../02_Systems/Progression/M_Research.md)) are not set yet.

| Tier | Upgrade gold | Reputation threshold |
| --- | --- | --- |
| Tier 1: Rustic Forge | — | — |
| Tier 2: Arcane Atelier | 1,500 | 200 |
| Tier 3: Astral Armotheca | 6,000 | 800 |

## Doors

Owner: [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md)

A door's tier is the first one that needs its realm's raws, as the realms stand today. Where the raws come from is open ([_Item_List › Gaps](../03_Entities/Items/_Item_List.md#gaps)), so these tiers can move.

| Location | Required tier | Gold price |
| --- | --- | --- |
| [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | I · Fire and Iron | Free (owned at start) |
| [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | III · Crucible and Powder | 1,000 |
| [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | V · Charge and Crystal | 2,000 |
| [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | VII · Ice | 2,000 |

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

Prices in gold, for one bundle or one piece. The tiers are the cut workshop tiers, and the parts are those of the cut pipelines; how the goods map to the eight tiers of the technology tree is not decided ([M_Research](../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated)).

| From tier | Ingredients | Parts | Helpers |
| --- | --- | --- | --- |
| Tier 1 | Bog Oak 30*, Iron Ore 36*, Ironwood 54*, Thorned Pelt 60*, Verdant Essence 75* | Bog Oak Hilt, Short Shaft or Long Shaft 55*, Iron Blade 70*, Verdant Core 80* | — |
| Tier 2 | Obsidian 75*, Brimstone 90*, Salamander Ichor 120* | Ironwood Hilt 70*, Obsidian Blade 90*, Ember Core 105* | Imp 600* |
| Tier 3 | Quartz 120*, Void Slime Core 135*, Glacial Ice-Ore 150*, Wraith Essence 150*, Star Metal Ore 165* | Void Core 120*, Glacial Blade 135*, Star Metal Blade 140* | — |

- **Parts:** the cheapest hilt and blade together cost as much as a letter of the [Adventurers Guild](Orders.md#client-archetypes) pays before multipliers.
- **Imp:** eight contract swords or more, so a finished contract stays the normal way to get one.

---
id: Processing
type: balancing
system: Processing
status: Draft
---

# Processing Balancing

> **System:** [_Processing_System](../02_Systems/Processing/_Processing_System.md)

Values marked `*` are initial values not yet validated by playtest.

Every table below names stations cut on 2026-12-27. The values stay as a starting point for the stations that took their jobs: Smelting Forge → Emberheart Forge, Anvil → Rune Anvil, Lathe and Carving Bench → Carving Spindle, Quenching Basin → Quenching Font, Arcane Extractor and Purity Distiller → Essence Alembic. The other stations of the technology tree ([_Prop_List](../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree)) have no values yet, and neither have the fade times of conditions ([M_Material_States](../02_Systems/Processing/M_Material_States.md)).

## Stations

Owner: [M_Resource_Processing](../02_Systems/Processing/M_Resource_Processing.md)

| Work | Duration | Max helpers |
| --- | --- | --- |
| Bellows heating | 4 s* | 2 |
| Lathe turning | 4 s* | 1 |
| Extractor grinding | 4 s* | 2 |

Speed bonus per extra helper: [Interaction › Continuous Interaction](Interaction.md#continuous-interaction).

## Station Building

Owner: [M_Station_Building](../02_Systems/Processing/M_Station_Building.md)

Placeholders until building exists.

| Station | Gold | Materials |
| --- | --- | --- |
| Smelting Forge | 400* | 6 Iron Ore* |
| Anvil | 350* | 8 Iron Ore* |
| Quenching Basin | 250* | 4 Bog Oak* |
| Lathe | 300* | 6 Bog Oak* |
| Carving Bench | 300* | 4 Bog Oak, 2 Thorned Pelt* |
| Arcane Extractor | 500* | 4 Ironwood, 2 Verdant Essence* |
| Purity Distiller | 600* | 4 Obsidian, 2 Verdant Essence* |

## Anvil Strike

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Strikes | 3 |  |
| Base Quality | 50 |  |
| Perfect strike | +15 Quality |  |
| Good strike | +5 Quality |  |
| Off-beat strike | −5 Quality |  |
| Cursor speed | 0.9 sweeps per second* |  |
| Perfect zone | 16% of the gauge* |  |
| Good zone | 8% on each side of the Perfect zone* |  |

## Carving

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Polishing | 2.5 s* | Up to 2 helpers; comes before the cuts |
| Cuts | 3* | Timed like anvil strikes, with the same zones |
| Cursor speed | 0.8 sweeps per second* |  |
| Base Quality | 60* |  |
| Perfect / good / off-beat cut | +13 / +5 / −5 Quality* | So a foundation can be Flawless too |

## Heat Regulation

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Sweet-spot hold | 4 s |  |
| Zone | 50–78% of the gauge* |  |
| Heating / cooling | 42% / 30% of the gauge per second* |  |
| Quality for the share of time in the zone | −15 to +45* | On a base of 50 |

## Accessibility

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Skip baseline Quality | 60 (Standard) |  |

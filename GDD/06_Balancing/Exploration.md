---
id: Exploration
type: balancing
system: Exploration
status: Draft
---

# Exploration Balancing

> **System:** [_Exploration_System](../02_Systems/Exploration/_Exploration_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Doors

Owner: [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Entry window | 90 s |  |
| Cooldown | 20 s |  |
| Drop-chute delivery | 1.5 s* | [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) |
| Purchase confirm hold | 1 s | [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md) |

## Nodes

Owner: [M_Node_Spawning](../02_Systems/Exploration/M_Node_Spawning.md), [M_Harvesting](../02_Systems/Exploration/M_Harvesting.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Active spawn points per band | 60–80%* |  |
| Rare variant chance | 10%* |  |
| Letter guarantee | ≥ 1 node per required material |  |
| Hits per Mineral Vein | 4–5 | Iron and Quartz 4, the others 5 |
| Strike interval | 0.6 s* | One hit per helper per interval |
| Hits per Arcane Flora | 3–4 | Bog Oak 3, Ironwood 4 |
| Max harvesters per node | 2 |  |
| Yield per node | 2–3 of its material* |  |
| Extra yield of a rare variant | 2 of its material* | On top of the normal yield |

Weight of each node type among the active points of a band:

| Realm | Outer Grounds | Deep Grounds |
| --- | --- | --- |
| [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Bog Oak 3, Iron Vein 2* | Ironwood 2, Iron Vein 2, Bog Oak 1* |
| [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Obsidian Vein 3, Iron Vein 1* | Brimstone Vein 3, Obsidian Vein 1* |
| [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Quartz Cluster only | Star Metal Vein 3, Quartz Cluster 1* |
| [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Glacial Vein 2, Iron Vein 1* | Glacial Vein only |

## Mobs

Owner: [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Active spawn zones per band (on creation) | 50–70%* |  |
| Chance of an ambusher beside a node | 15%* | Only in [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |

| Mob group | Outer Grounds | Deep Grounds |
| --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 1–2* | 2–3* |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | None | 1–2* |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 3–5* | 4–6* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | None | 1–2* |

## Realm Pressure

Owner: [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Level-up interval | every 60 s occupied* |  |
| Wandering spawn interval | 30 s at level 0, −5 s per level, minimum 8 s* |  |
| Max simultaneous mobs | 12 at level 0, +2 per level, hard cap 20* |  |
| Deep groups spawning in Outer Grounds | from level 3* |  |

## Targets

Owner: [_Exploration_System](../02_Systems/Exploration/_Exploration_System.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Typical run length | 2–4 min | Design target, not a limit |
| Quick supply run | ~2 min |  |
| Outer Grounds crossing time | < 1 min | Layout target |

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
| Hits per Arcane Flora | 3–5 | Bog Oak 3, Ironwood, Ash Wood* and Willow* 4, Ebony 5* |
| Max harvesters per node | 2 |  |
| Yield per node | 2–3 of its material* |  |
| Extra yield of a rare variant | 2 of its material* | On top of the normal yield |
| Extras of every tree in L01 | Bark: 50%, 1–2 pieces*. Sap: 20%, 1 piece* | On top of the timber |

Weight of each node type among the active points of a band:

| Realm | Outer Grounds | Deep Grounds |
| --- | --- | --- |
| [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Bog Oak 3, Iron Vein 2* | Ironwood 2, Iron Vein 2, Bog Oak 1* |
| [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Obsidian Vein 3, Ash Wood 2, Iron Vein 1* | Brimstone Vein 3, Obsidian Vein 1, Ash Wood 1* |
| [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Quartz Cluster 3, Ebony 2* | Star Metal Vein 3, Quartz Cluster 1, Ebony 1* |
| [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Glacial Vein 2, Willow 2, Iron Vein 1* | Glacial Vein 3, Willow 1* |

## Mobs

Owner: [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Spawn ring around a player | 18–22 m* | Outside the view of the [realm camera](#realm-camera) |
| A horde mob counts as left behind | further than 32 m from every player and rig* | It is moved into the ring |
| Active beast zones (on creation) | 50–70%* | Deep Grounds |
| Chance of an ambusher beside a node | 15%* | Only in [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |

How many beasts an active zone spawns: [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) in L02 and [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) in L04, 1–2 each*; none in L01 and L03.

### Waves

Owner: [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)

Every place of a wave is filled by weight among the mobs that the pressure level allows. The number in brackets is the most of its kind in one player's wave.

| Realm | From level 0 | From level 1 | From level 2 |
| --- | --- | --- | --- |
| [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Bramble Stalker 5, Thorn Mite 5* | Thornspitter 1 (2)* | Barkback 1 (1)* |
| [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Cinder Mite 8* | Ashspitter 1 (3)* | Slagback 1 (1)* |
| [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Void Slime 8* | Shardspitter 1 (3)* | Geodeback 1 (1)* |
| [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Rime Mite 8* | Hailspitter 1 (3)* | Rimeback 1 (2)* |

## Horde Forecast

Owner: [M_Horde_Forecast](../02_Systems/Exploration/M_Horde_Forecast.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Hardened | Half the strength* | Strength: [Combat › Weapon Modifiers](Combat.md#weapon-modifiers) |
| Weak | One and a half times the strength* |  |
| Turns after | 3 expeditions into the realm* | As long as a treatment on Ash Wood holds ([Crafting › Foundation Timber](Crafting.md#foundation-timber)) |

## Harvest Rigs

Owner: [M_Harvest_Rigs](../02_Systems/Exploration/M_Harvest_Rigs.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Setting up | 2 s* | A hold at the node |
| Yield | 1 unit of the node's main material every 8 s* | A rare node: every 5 s* |
| Health | 200* | Touch and shots hurt it like a player; it has no armour |
| Rigs standing at once in a realm | 3* | However many players are there |

## Realm Pressure

Owner: [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Level-up interval | every 60 s occupied* |  |
| First wave | 5 s after the first player has arrived* | In the Entry nobody is hunted, however long they stay |
| Wave interval | 15 s at level 0, −1.5 s per level, minimum 6 s* |  |
| Wave size per player | 10 at level 0, +4 per level, maximum 30* |  |
| Max simultaneous mobs per realm | 60 at level 0, +20 per level, hard cap 150* | The hard cap waits for a networking test with four players |
| Beasts arriving with the waves | 1 per wave from level 3* |  |

## Realm Camera

Owner: [M_Realm_Camera](../02_Systems/Exploration/M_Realm_Camera.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Angle down from the horizon | 55°* |  |
| Distance to the player | 18 m* |  |
| Field of view | 38°, from top to bottom* | At 16:9 the farthest corner of the picture is 17.6 m from the player, just inside the spawn ring |

## Targets

Owner: [_Exploration_System](../02_Systems/Exploration/_Exploration_System.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Typical run length | 2–4 min | Design target, not a limit |
| Quick supply run | ~2 min |  |
| Outer Grounds crossing time | < 1 min | Layout target |

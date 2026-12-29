---
id: E_Mite
type: entity
category: Mobs
status: Draft
---

# Mite

> **Roster:** [_Mob_Roster](../../_Mob_Roster.md) · **Technical:** [Horde](../../../../../Technical_Design/Exploration/Horde.md)

## Description & Role

The swarmer of the horde: tiny, quick for its size and dead after a hit or two. It gives every realm a crowd to cut through, so arcs, Burst, Chain and a staff's line always have something to bite on.

Each realm has its own skin of it: another name, colour and drop, the same behaviour.

| Skin | Realm |
| --- | --- |
| Thorn Mite | [L01_Verdant_Corruption](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |
| Cinder Mite | [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) |
| Rime Mite | [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) |

[L03_Astral_Quarry](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) has the [E_Void_Slime](../E_Void_Slime/E_Void_Slime.md) in its place.

## Behaviour & States

- **Archetype:** Swarm ([_Mob_Roster › Behaviour Archetypes](../../_Mob_Roster.md#behaviour-archetypes)).
- Runs at the nearest player or rig and hurts by touch. Mites fan out around whoever they reach, so standing still means being surrounded.
- Small: pushed and staggered by every sword.

## Stats

Health, armour, damage and speed of each skin: [Combat › Mobs](../../../../06_Balancing/Combat.md#mobs). How many arrive and when: [Exploration › Waves](../../../../06_Balancing/Exploration.md#waves).

## Outputs

A mite of L02 and L04 is the horde's source of its realm's essence core; a Thorn Mite drops the Verdant Essence Core like the Bramble Stalker. Chances: [Combat › Mob Drops](../../../../06_Balancing/Combat.md#mob-drops).

## UI

Health display: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Appears In

- [L01_Verdant_Corruption](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md)
- [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md)
- [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md)
- [F04_Combat](../../../../01_Features/F04_Combat.md)

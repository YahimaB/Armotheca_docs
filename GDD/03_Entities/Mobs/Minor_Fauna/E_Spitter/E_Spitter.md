---
id: E_Spitter
type: entity
category: Mobs
status: Draft
---

# Spitter

> **Roster:** [_Mob_Roster](../../_Mob_Roster.md) · **Technical:** [Horde](../../../../../Technical_Design/Exploration/Horde.md)

## Description & Role

The marksman of the horde. It breaks the rule that danger is only where the crowd is, and gives a reason to reach into the crowd: range, Seeking, Chain.

Each realm has its own skin of it: another name, colour and drop, the same behaviour.

| Skin | Realm |
| --- | --- |
| Thornspitter | [L01_Verdant_Corruption](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |
| Ashspitter | [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) |
| Shardspitter | [L03_Astral_Quarry](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) |
| Hailspitter | [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) |

## Behaviour & States

- **Archetype:** Spitter ([_Mob_Roster › Behaviour Archetypes](../../_Mob_Roster.md#behaviour-archetypes)).
- Comes within shooting distance and stays there: it backs off when a player comes closer and follows when they go.
- **Shot:** it stops, swells for a moment, then spits one slow projectile at where the player stood. The swelling is long enough to step out of the line. A hit interrupts harvesting ([M_Harvesting](../../../../02_Systems/Exploration/M_Harvesting.md)).
- Does not hurt by touch. Small: any push breaks off its shot.

## Stats

Health, armour, damage and speed of each skin: [Combat › Mobs](../../../../06_Balancing/Combat.md#mobs). How many arrive and when: [Exploration › Waves](../../../../06_Balancing/Exploration.md#waves).

## Outputs

The essence core of its realm, a little more often than the rest of the horde. Chances: [Combat › Mob Drops](../../../../06_Balancing/Combat.md#mob-drops).

## UI

Health display: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Appears In

- [L01_Verdant_Corruption](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md)
- [L02_Pyroclastic_Trench](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md)
- [L03_Astral_Quarry](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md)
- [L04_Frostbite_Cavern](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md)
- [F04_Combat](../../../../01_Features/F04_Combat.md)

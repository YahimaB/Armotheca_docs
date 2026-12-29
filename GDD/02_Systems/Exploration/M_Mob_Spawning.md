---
id: M_Mob_Spawning
type: mechanic
system: Exploration
status: Draft
---

# Mob Spawning

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [Horde](../../../Technical_Design/Exploration/Horde.md) (waves), [Mob_AI](../../../Technical_Design/Exploration/Mob_AI.md) (beasts)

## Summary

Hordes of Minor Fauna arrive in waves around the players for as long as a realm is occupied. Elemental Beasts wait in hand-made zones and later come with the waves.

## Rules

1. **Waves:** at an interval a wave of Minor Fauna spawns for each player in the realm, on walkable ground in a ring around that player and outside what their camera shows ([M_Realm_Camera](M_Realm_Camera.md)). Every mob of the wave goes for the nearest player or rig ([M_Harvest_Rigs](M_Harvest_Rigs.md)); spitters stop at shooting distance.
2. **More players, more mobs:** every player gets a wave of their own, so the horde grows with the team. Mob health does not change with the number of players.
3. **What a wave holds** comes from the weighted table of the realm. It grows with the pressure level: first only mobs that hurt by touch, then a few spitters, then a shellback ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)). Only the number of spitters and shellbacks in one wave is limited.
4. **No wave spawns for a player in the Entry area or in the Apex Arena**, and no mob spawns inside the Entry. Mobs can chase players into both.
5. **The horde keeps up:** a horde mob left far behind every player is moved into the ring around the nearest one.
6. **Elemental Beasts** have hand-placed spawn zones in the Deep Grounds of each realm layout. On door open each zone rolls whether it is active and which group it spawns. From a set pressure level, beasts also arrive with the waves in every band ([M_Realm_Pressure](M_Realm_Pressure.md)).
7. **Ambushers** spawn hidden next to some nodes and wake when harvesting starts ([M_Harvesting](M_Harvesting.md)).
8. **Letter guarantee:** if an active letter needs a mob drop available in this realm, that mob is part of the waves or of an active zone from the start, and the first kill of it drops the ingredient for certain. If the ingredient is not in that mob's inventory, it is added when the mob dies.
9. **Size, interval and the number alive at once** are set by the pressure level ([M_Realm_Pressure](M_Realm_Pressure.md)). A wave that would pass the alive cap spawns only as many mobs as still fit.
10. Mobs do not leave the realm and never follow players through the Exit Portal or the door.
11. **What a mob will drop** is rolled when it spawns ([_Mob_Roster › The Mob Inventory](../../03_Entities/Mobs/_Mob_Roster.md#the-mob-inventory)).

## Tunable Parameters

Values: [Exploration › Mobs](../../06_Balancing/Exploration.md#mobs), [Exploration › Waves](../../06_Balancing/Exploration.md#waves)

## Dependencies

- [_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md), [M_Realm_Instancing](M_Realm_Instancing.md), [M_Letter_Flow](../Orders/M_Letter_Flow.md)

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F04_Combat](../../01_Features/F04_Combat.md)

---
id: _Mob_Roster
type: roster
status: Draft
---

# Mob Roster

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Combat › Mobs](../../06_Balancing/Combat.md#mobs) · **Technical:** [Horde](../../../Technical_Design/Exploration/Horde.md) (Minor Fauna), [Mob_AI](../../../Technical_Design/Exploration/Mob_AI.md) (beasts and guardians)

## Overview

Mobs are the danger and the second resource source of every realm. They come as a horde that closes in on players from every side, hardest on those who stand still to harvest, and they drop the essence cores that wands and staves are made from. They are simple, readable enemies built on a few behaviour archetypes, so they work with weapons that attack by themselves ([F04_Combat](../../01_Features/F04_Combat.md)). Look and modeling requirements shared by all mobs: [Characters and Creatures §1](../../../Art_Direction/00_Basics/Characters_and_Creatures.md#1-shared-rules).

### Categories

| Category | Role | Where | Folder |
|---|---|---|---|
| **Minor Fauna** | The horde: weak, many, arriving in waves | Outer and Deep Grounds | `Minor_Fauna/` |
| **Elemental Beasts** | Tough single threats inside the horde, with elemental attacks | Deep Grounds; later with the waves in every band | `Elemental_Beasts/` |
| **Apex Guardian** | Boss, one per realm | Apex Arena | `Apex_Guardians/` |

### Behaviour Archetypes

| Archetype | Behaviour | Counter |
|---|---|---|
| **Chaser** | Walks straight at the nearest player. Minor Fauna hurt by touch; a beast ends its run with a telegraphed lunge or dash | Keep moving and let the weapons work; roll through a beast's lunge |
| **Swarm** | Very weak, in large numbers, surrounds players and hurts by touch | Sword arcs and effects that hit several at once |
| **Brute** | Big, slow, heavily armoured; pushes through the crowd and hurts hard by touch | Outrun it; heavy hits, Keen, Slayer, Sunder |
| **Spitter** | Keeps its distance, stops, swells and fires one slow projectile | Step out of the line; range, or a push that breaks the shot |
| **Ranged** | A beast that keeps distance and fires slow projectiles | Step or roll out of the line, close in until the swords reach |
| **Ambusher** | Hides near nodes, wakes when a node is harvested | Guard harvesters |

### Shared Rules

1. Each mob type has fixed **health**, **armour** and **damage** defined in data, and is either big or not. What a player's hit does with them: [M_Hit_Rules](../../02_Systems/Combat/M_Hit_Rules.md).
2. **Minor Fauna hurt by touch**, all but the spitters. A player touched by one takes its damage; the same mob hurts again only after an interval, and the player's invulnerability after a hit limits what a whole crowd can do ([M_Health_And_Downed](../../02_Systems/Combat/M_Health_And_Downed.md)).
3. **Elemental Beasts, Apex Guardians and spitters attack**, and every attack is telegraphed long enough to step or roll away.
4. An Elemental Beast and a brute have a guaranteed main drop; the rest of the Minor Fauna have theirs only by chance, because so many of them die. Both can have chance-based extras ([Combat › Mob Drops](../../06_Balancing/Combat.md#mob-drops)). Where a drop is until the mob dies: [The Mob Inventory](#the-mob-inventory).
5. Big enemies are never pushed or staggered; all others are, by every sword hit.
6. **The horde goes for whatever is nearest:** a player, or a planted rig ([M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md)). Mobs ignore dropped cargo.
7. **A realm's skins behave alike.** Mites, shellbacks and spitters are one mob each with a skin per realm, so a player who has learned one knows all four.
8. How the horde arrives and grows: [M_Mob_Spawning](../../02_Systems/Exploration/M_Mob_Spawning.md), [M_Realm_Pressure](../../02_Systems/Exploration/M_Realm_Pressure.md).

### The Mob Inventory

What a mob will drop is in its mob inventory, an inventory with one group of slots, the loot slots ([M_Inventory › Inventories](../../02_Systems/Inventory/M_Inventory.md#inventories)).

- **Filled when the mob spawns,** from its drop table ([Combat › Mob Drops](../../06_Balancing/Combat.md#mob-drops)). Many of the horde come out of that roll with nothing. A Guardian holds its catalyst.
- **Slot count:** as many units as the drop table can give at most.
- **Item filter:** the items of the drop table.
- **Clocks:** none runs. What mobs drop has no clock.
- **Nobody takes anything out of a living mob.** When it dies, its units drop into the scene inventory of the realm ([M_Inventory › The Scene Inventory](../../02_Systems/Inventory/M_Inventory.md#the-scene-inventory)). A player who walks over them takes them into the backpack ([M_Inventory_Player › Taking](../../02_Systems/Inventory/M_Inventory_Player.md#taking)).
- **A mob that is still alive when the realm goes** takes its units with it.

### Apex Guardians

1. One per realm, in the Apex Arena, guarding that realm's Primordial Catalyst ([E_Primordial_Catalyst](../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md)).
2. Multi-phase fights with telegraphed area attacks designed for 1–4 players; health scales with player count.
3. Defeating a Guardian drops its catalyst. The Guardian stays gone once that catalyst stands on the pedestal in the workshop, so a catalyst lost on the way home can be won again. Prestige mode brings all Guardians back ([M_Prestige](../../02_Systems/Endgame/M_Prestige.md)).
4. A Guardian sleeps until a player comes close or hits it, then uses its attacks in turn. The marked ground is exactly what is hit:
   - **Ring:** the area around the Guardian.
   - **Circles:** spots where players stand, at least one per player.
   - **Line:** a strip straight ahead of the Guardian.
   - **Volley:** a fan of projectiles.
5. Each new phase makes the Guardian faster, changes its attacks and calls mobs of its realm for help, up to the realm's mob cap.

## Roster

| ID | Name | Group | Archetype | Appears In | Status |
| --- | --- | --- | --- | --- | --- |
| [E_Bramble_Stalker](Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | Bramble Stalker | Minor Fauna | Chaser / Ambusher | [L01](../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Draft |
| [E_Void_Slime](Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | Void Slime | Minor Fauna | Swarm | [L03](../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Draft |
| [E_Mite](Minor_Fauna/E_Mite/E_Mite.md) | Mite: Thorn Mite, Cinder Mite, Rime Mite | Minor Fauna | Swarm | [L01](../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md), [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md), [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Draft |
| [E_Shellback](Minor_Fauna/E_Shellback/E_Shellback.md) | Shellback: Barkback, Slagback, Geodeback, Rimeback | Minor Fauna | Brute | Every realm | Draft |
| [E_Spitter](Minor_Fauna/E_Spitter/E_Spitter.md) | Spitter: Thornspitter, Ashspitter, Shardspitter, Hailspitter | Minor Fauna | Spitter | Every realm | Draft |
| [E_Fire_Salamander](Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | Fire Salamander | Elemental Beast | Ranged | [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Draft |
| [E_Frost_Wraith](Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | Frost Wraith | Elemental Beast | Chaser | [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Draft |
| [E_Verdant_Elder](Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | Verdant Elder | Apex Guardian | — | [L01](../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Draft |
| [E_Pyroclastic_Apex](Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | Pyroclastic Apex | Apex Guardian | — | [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Draft |
| [E_Astral_Sovereign](Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | Astral Sovereign | Apex Guardian | — | [L03](../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Draft |
| [E_Frost_Wyrm](Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | Frost Wyrm | Apex Guardian | — | [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Draft |

## Gaps

- The three new mobs have no look yet: neither an art section nor prompt pieces for any of their eleven skins. The build shows placeholders of a few blocks with a silhouette per mob ([Horde › Data](../../../Technical_Design/Exploration/Horde.md#data)).
- Which mob drops which raw in the end is open, with the sources of all raws ([_Item_List › Gaps](../Items/_Item_List.md#gaps)).

---
id: _Mob_Roster
type: roster
status: Draft
---

# Mob Roster

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Combat › Mobs](../../06_Balancing/Combat.md#mobs) · **Technical:** [Mob_AI](../../../Technical_Design/Exploration/Mob_AI.md)

## Overview

Mobs are the danger and the second resource source of every realm. They come as a horde that closes in on players from every side, hardest on those who stand still to harvest, and they drop the organic ingredients — essences, cores, ichor — that wand and staff cores need. They are simple, readable enemies built on a few behaviour archetypes, so they work with weapons that attack by themselves ([F04_Combat](../../01_Features/F04_Combat.md)). Look and modeling requirements shared by all mobs: [Characters and Creatures §1](../../../Art_Direction/00_Basics/Characters_and_Creatures.md#1-shared-rules).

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
| **Ranged** | Keeps distance, fires slow projectiles | Step or roll out of the line, close in until the swords reach |
| **Swarm** | Very weak, in large numbers, surrounds players | Sword arcs and effects that hit several at once |
| **Ambusher** | Hides near nodes, wakes when a node is harvested | Guard harvesters |

### Shared Rules

1. Each mob type has fixed **health** and fixed **damage** defined in data. Player weapons deal their Base Damage per hit, changed by their modifiers ([_Combat_System](../../02_Systems/Combat/_Combat_System.md)).
2. **Minor Fauna hurt by touch.** A player touched by one takes its damage; the same mob hurts again only after an interval, and the player's invulnerability after a hit limits what a whole crowd can do ([M_Health_And_Downed](../../02_Systems/Combat/M_Health_And_Downed.md)).
3. **Elemental Beasts and Apex Guardians attack**, and every attack is telegraphed long enough to roll away.
4. On death an Elemental Beast drops a guaranteed main drop; Minor Fauna drop theirs only by chance, because so many of them die. Both can drop chance-based extras ([Combat › Mob Drops](../../06_Balancing/Combat.md#mob-drops)). Drops are collected like node yields ([M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md)).
5. Minor Fauna are pushed and staggered by sword hits; Elemental Beasts and Apex Guardians are not.
6. How the horde arrives and grows: [M_Mob_Spawning](../../02_Systems/Exploration/M_Mob_Spawning.md), [M_Realm_Pressure](../../02_Systems/Exploration/M_Realm_Pressure.md).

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
| [E_Fire_Salamander](Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | Fire Salamander | Elemental Beast | Ranged | [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Draft |
| [E_Frost_Wraith](Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | Frost Wraith | Elemental Beast | Chaser | [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Draft |
| [E_Verdant_Elder](Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | Verdant Elder | Apex Guardian | — | [L01](../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Draft |
| [E_Pyroclastic_Apex](Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | Pyroclastic Apex | Apex Guardian | — | [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Draft |
| [E_Astral_Sovereign](Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | Astral Sovereign | Apex Guardian | — | [L03](../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) | Draft |
| [E_Frost_Wyrm](Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | Frost Wyrm | Apex Guardian | — | [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Draft |

## Gaps

- This roster is the minimum per realm; additional mobs per realm are expected.
- [L02](../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) and [L04](../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) have no Minor Fauna, so no horde forms there: each needs a horde mob before its waves can work.
- No mob has armour, no hit can be critical and no class of big enemies exists. The modifiers Keen, Sunder, Hard and Slayer need them ([M_Attack_Modifiers › Open Questions](../../02_Systems/Combat/M_Attack_Modifiers.md#open-questions)).
- Which mob drops which raw of the technology tree is open, with the sources of all raws ([_Item_List › Gaps](../Items/_Item_List.md#gaps)).

## Open Questions

- Do mobs attack workshop-bound items (e.g. destroy dropped cargo), or only players?
- Should elemental beasts resist or be weak to elements once element effects exist?

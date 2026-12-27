---
id: _World_Map
type: world-map
status: Draft
---

# World Map

> **Overview:** [Vision](../00_Overview/Vision.md) · **Technical:** [Realm_Loading](../../Technical_Design/Exploration/Realm_Loading.md)

## Structure

The workshop floats in the ethereal void; its Threshold of Portals holds Magic Doors, each opening onto one **separate realm** — a compact, hand-crafted pocket dimension with its own look, resources and monsters. Variety comes from four strongly themed realms, each with a fresh resource and mob arrangement every time its door opens ([M_Realm_Instancing](../02_Systems/Exploration/M_Realm_Instancing.md)).

| ID | Location | Main Elements |
|---|---|---|
| [L00_Workshop](L00_Workshop/L00_Workshop.md) | The Armotheca workshop | — |
| [L01_Verdant_Corruption](L01_Verdant_Corruption/L01_Verdant_Corruption.md) | Verdant Corruption | Physical, Arcane |
| [L02_Pyroclastic_Trench](L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) | Pyroclastic Trench | Fire |
| [L03_Astral_Quarry](L03_Astral_Quarry/L03_Astral_Quarry.md) | Astral Quarry | Arcane, Lightning |
| [L04_Frostbite_Cavern](L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) | Frostbite Cavern | Frost |

Each realm is the main source of specific materials ([_Item_List › Materials](../03_Entities/Items/_Item_List.md#materials)), so active letters dictate which door to open. How doors unlock: [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md), [Progression › Doors](../06_Balancing/Progression.md#doors).

## Realm Bands

Every realm has the same four bands, one behind the other:

1. **Entry:** arrival point with the [E_Exit_Portal](../03_Entities/Props/Interactive/E_Exit_Portal/E_Exit_Portal.md) and the [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md). It is free of mob spawns, but not safe from chasing mobs ([M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)).
2. **Outer Grounds:** close to the Entry, with the more common nodes and, in some realms, Minor Fauna. Suited to short supply runs and kept small enough to cross quickly.
3. **Deep Grounds:** further away, with the rarer nodes and the stronger mobs or larger groups. Reaching them means staying longer under rising Realm Pressure ([M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md)).
4. **Apex Arena:** holds the realm's Apex Guardian behind a gate. It opens when a tier of the technology tree is complete, another one for each realm ([M_Research](../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated)). Since realms have no time limit, the fight fits in a normal expedition.

Players enter a realm through its [E_Magic_Door](../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) in the workshop and see [UI_Realm_Pressure](../05_UI/Hud/UI_Realm_Pressure.md) while inside. The shared lighting of realms: [Colour and Light §4](../../Art_Direction/00_Basics/Colour_and_Light.md#4-light). Layout targets (crossing time): [Exploration › Targets](../06_Balancing/Exploration.md#targets).

## Open Questions

- Should element-specific hazards exist (lava floors, slippery ice) and interact with movement?

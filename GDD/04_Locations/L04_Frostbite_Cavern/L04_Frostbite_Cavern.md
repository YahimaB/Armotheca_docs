---
id: L04_Frostbite_Cavern
type: location
unlock: Tier VII + gold
status: Draft
---

# Frostbite Cavern

> **World:** [_World_Map](../_World_Map.md) · **Technical:** [Realm_Loading](../../../Technical_Design/Exploration/Realm_Loading.md)

## Purpose in Progression

The main source of the materials of Tier VII: Glacial Ice-Ore, Wraith Essence Cores and Willow.

## Layout

The shared bands: [_World_Map › Realm Bands](../_World_Map.md#realm-bands). No layout sketch yet; add it under `Maps/`.

## Encounters

| Mob | Where |
| --- | --- |
| [E_Mite](../../03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md) (Rime Mite) | With the waves; the horde of this realm |
| [E_Spitter](../../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md) (Hailspitter), [E_Shellback](../../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md) (Rimeback) | With the waves, as Realm Pressure rises |
| [E_Frost_Wraith](../../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | Deep Grounds |
| [E_Frost_Wyrm](../../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | Apex Arena |

Group sizes: [Exploration › Mobs](../../06_Balancing/Exploration.md#mobs).

## Nodes

| Entity | Outer Grounds | Deep Grounds |
| --- | --- | --- |
| [E_Mineral_Vein](../../03_Entities/Props/Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md) | Glacial Vein, Iron Vein | Glacial Vein |
| [E_Arcane_Flora](../../03_Entities/Props/Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md) | Willow | Willow |

Each opening rolls new nodes from this table ([M_Node_Spawning](../../02_Systems/Exploration/M_Node_Spawning.md)). Weights: [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes).

## Mood & Lighting

Ice caves. Look, light and prompts: [L04_Scene](../../../Art_Direction/02_Locations/L04_Frostbite_Cavern/L04_Scene.md).

---
id: _Exploration_Module
type: module
module: Exploration
namespace: Armotheca.Exploration
status: Draft
---

# Exploration Module

> **Design:** [_Exploration_System](../../GDD/02_Systems/Exploration/_Exploration_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Door_Lifecycle](../../GDD/02_Systems/Exploration/M_Door_Lifecycle.md) | [Door_Instances](Door_Instances.md) |
| [M_Door_Purchase](../../GDD/02_Systems/Exploration/M_Door_Purchase.md) | [_Progression_Module](../Progression/_Progression_Module.md#technical-specifications) (purchase); [Door_Instances](Door_Instances.md) (locked state, door data) |
| [M_Realm_Instancing](../../GDD/02_Systems/Exploration/M_Realm_Instancing.md) | [Realm_Loading](Realm_Loading.md) |
| [M_Harvesting](../../GDD/02_Systems/Exploration/M_Harvesting.md), [M_Node_Spawning](../../GDD/02_Systems/Exploration/M_Node_Spawning.md) | [Resource_Nodes](Resource_Nodes.md) |
| [M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md), [M_Realm_Pressure](../../GDD/02_Systems/Exploration/M_Realm_Pressure.md) | [Horde › Waves](Horde.md#waves); beast zones in [Mob_AI](Mob_AI.md) |
| Minor Fauna: [E_Bramble_Stalker](../../GDD/03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md), [E_Void_Slime](../../GDD/03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md), [E_Mite](../../GDD/03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md), [E_Shellback](../../GDD/03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), [E_Spitter](../../GDD/03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md) | [Horde](Horde.md) |
| Elemental Beasts and Apex Guardians ([_Mob_Roster](../../GDD/03_Entities/Mobs/_Mob_Roster.md)) | [Mob_AI](Mob_AI.md) |
| [M_Realm_Camera](../../GDD/02_Systems/Exploration/M_Realm_Camera.md) | [_Movement_Module › Cameras](../Movement/_Movement_Module.md#cameras) |
| [E_Magic_Door](../../GDD/03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md), [E_Exit_Portal](../../GDD/03_Entities/Props/Interactive/E_Exit_Portal/E_Exit_Portal.md), [E_Aether_Chute](../../GDD/03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) | [Door_Instances](Door_Instances.md) |
| [E_Mineral_Vein](../../GDD/03_Entities/Props/Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md), [E_Arcane_Flora](../../GDD/03_Entities/Props/Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md) | [Resource_Nodes](Resource_Nodes.md) |
| [_World_Map](../../GDD/04_Locations/_World_Map.md) and realms L01–L04 | [Realm_Loading](Realm_Loading.md) |
| [M_Horde_Forecast](../../GDD/02_Systems/Exploration/M_Horde_Forecast.md) | [Horde › Forecast](Horde.md#forecast) |
| [M_Harvest_Rigs](../../GDD/02_Systems/Exploration/M_Harvest_Rigs.md) | [Resource_Nodes › Harvest Rigs](Resource_Nodes.md#harvest-rigs) |
| [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md) (counting expeditions) | [Door_Instances › Counting Treatments](Door_Instances.md#counting-treatments) |

Topics:

- [Door_Instances](Door_Instances.md): door state machine, membership, exit portal, drop-chute, baskets, counting of treatments.
- [Realm_Loading](Realm_Loading.md): realm scenes, lifetime, population and isolation.
- [Resource_Nodes](Resource_Nodes.md): node definitions, spawn tables, harvesting and rigs.
- [Horde](Horde.md): Minor Fauna as data, waves, Realm Pressure and the forecast.
- [Mob_AI](Mob_AI.md): Elemental Beasts, Apex Guardians and `MobDirector`.

---

## Shared State

- **Door membership and timestamps** (`DimensionalDoor`, host): who may enter, when entry closes, when the door is ready again.
- **Realm instance** (`RealmInstance`, owned by its door): loaded scene, `RealmSeed`, occupancy flag, populated nodes and mobs.
- **Loose units and what will drop** (types of the [Inventory module](../Inventory/_Inventory_Module.md#inventories)): the `SceneInventory` of a realm, the `NodeInventory` of a node, the `MobInventory` of a mob.
- **Pressure level** (`WaveDirector`, host; replicated by `MobDirector`): advances only while the realm is occupied.
- **Targets of a realm** (`TargetField`, in `RealmScope`): filled by horde and creatures, read by Combat.
- **Forecast** (`DoorForecast`, host; replicated): read by Combat through `ITreatmentForecast`.
- **Active-letter material set** (from [_Orders_Module](../Orders/_Orders_Module.md)): read by node and mob population guarantees.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `DimensionalDoor.OnStateChanged` | Door state changes | Door visuals, prompts |
| `DimensionalDoor.OnMembersChanged` | Expedition membership changes | Sealed-door member names |
| `ExitPortal.OnUsed` | A player leaves the realm | Door occupancy |
| `AetherDropChute.OnItemShipped`, `HarvestRig.OnSent` | An item is deposited; a rig has gathered a unit | Workshop receiving basket |
| `HarvestRig.OnOverrun` | A rig broke | Messages, audio |
| `DoorForecast.OnTurned` | A forecast has turned | Door forecast, messages |
| `HordeSystem.OnLives` (every peer) | Mobs were spawned, died, or began to swell | Horde view, audio |
| `ResourceNode.OnStruck` | A node takes a hit | Node VFX / SFX, ambusher wake-up |
| `MobBrain.OnTelegraph` | A mob starts its wind-up | Telegraph VFX / SFX |
| `MobDirector.PressureLevel` (replicated, read) | Pressure level rises | [UI_Realm_Pressure](../../GDD/05_UI/Hud/UI_Realm_Pressure.md), music |

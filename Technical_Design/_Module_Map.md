---
id: _Module_Map
type: map
status: Draft
---

# Module Map

> **Overview:** [Technical Overview](Technical_Overview.md) · **Architecture:** [_Architecture_Map](Architectures/_Architecture_Map.md) · **Naming:** [Assets Naming §3](../Guidelines/Assets_Naming.md)

Each module is one `Armotheca.<Module>` namespace, one assembly (`Scripts/<Module>/Armotheca.<Module>.asmdef`) and one folder here, named like its GDD system.

## Modules

| Module | Namespace | GDD system | Doc | Depends on |
| --- | --- | --- | --- | --- |
| Core | `Armotheca.Core` | — | [_Core_Module](Core/_Core_Module.md) | — |
| Networking | `Armotheca.Networking` | — (serves [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md)) | [_Networking_Module](Networking/_Networking_Module.md) | Core |
| Movement | `Armotheca.Movement` | [Movement](../GDD/02_Systems/Movement/_Movement_System.md) | [_Movement_Module](Movement/_Movement_Module.md) | Core |
| Inventory (designed, not built) | `Armotheca.Inventory` | [Inventory](../GDD/02_Systems/Inventory/_Inventory_System.md) | [_Inventory_Module](Inventory/_Inventory_Module.md) | Core (planned; no assembly yet) |
| Interaction | `Armotheca.Interaction` | [Interaction](../GDD/02_Systems/Interaction/_Interaction_System.md) | [_Interaction_Module](Interaction/_Interaction_Module.md) | Core, Movement |
| Combat | `Armotheca.Combat` | [Combat](../GDD/02_Systems/Combat/_Combat_System.md) | [_Combat_Module](Combat/_Combat_Module.md) | Core, Movement, Interaction, Crafting |
| Crafting | `Armotheca.Crafting` | [Crafting](../GDD/02_Systems/Crafting/_Crafting_System.md) | [_Crafting_Module](Crafting/_Crafting_Module.md) | Core, Interaction |
| Processing | `Armotheca.Processing` | [Processing](../GDD/02_Systems/Processing/_Processing_System.md) | [_Processing_Module](Processing/_Processing_Module.md) | Core, Crafting, Interaction, Progression |
| Automation | `Armotheca.Automation` | [Processing](../GDD/02_Systems/Processing/_Processing_System.md) (transport and building) | [_Automation_Module](Automation/_Automation_Module.md) | Core, Movement, Interaction, Crafting, Progression, Processing, Orders |
| Orders | `Armotheca.Orders` | [Orders](../GDD/02_Systems/Orders/_Orders_System.md) | [_Orders_Module](Orders/_Orders_Module.md) | Core, Interaction, Crafting, Progression |
| Progression | `Armotheca.Progression` | [Progression](../GDD/02_Systems/Progression/_Progression_System.md) | [_Progression_Module](Progression/_Progression_Module.md) | Core, Networking, Interaction, Crafting |
| Market | `Armotheca.Market` | [Progression](../GDD/02_Systems/Progression/_Progression_System.md) (the Void Merchant) | [_Market_Module](Market/_Market_Module.md) | Core, Interaction, Crafting, Progression, Automation |
| Endgame | `Armotheca.Endgame` | [Endgame](../GDD/02_Systems/Endgame/_Endgame_System.md) | [_Endgame_Module](Endgame/_Endgame_Module.md) | Core, Interaction, Crafting, Processing, Progression |
| Exploration | `Armotheca.Exploration` | [Exploration](../GDD/02_Systems/Exploration/_Exploration_System.md) | [_Exploration_Module](Exploration/_Exploration_Module.md) | Core, Movement, Interaction, Crafting, Combat, Progression |
| Feedback | `Armotheca.Feedback` | — (sounds, music and particles of every system) | None yet | every module it gives a voice to |
| UI | `Armotheca.UI` | — (serves [_UI_Flow](../GDD/05_UI/_UI_Flow.md)) | [_UI_Module](UI/_UI_Module.md) | every module it displays |

`Depends on` lists the modules each assembly references. Layers, ports and the rules for adding a dependency: [Module_Architecture](Architectures/Module_Architecture.md#2-module-layers).

**Inventory was designed on 2026-12-29 and is not built.** It has no assembly, and no module references it yet, so no other row names it under `Depends on`.

- **Will reference it:** Interaction, Crafting, Progression, Processing, Automation, Orders, Exploration, Market and Endgame, whose props, mobs and nodes have an inventory. Combat reads the weapon slots and UI displays the inventories, so both need the reference too.
- **It references** Core only.
- **Until it is built,** its code lives mostly in Core, Interaction, Processing and Automation ([Implementation_Status](../Development_Phases/Implementation_Status.md#where-the-build-differs-from-the-docs), [build plan](../Development_Phases/Build_Plan_Factory_And_Combat.md#left-for-later)).

## Entities and UI

Where each GDD entity, location and screen is implemented.

| GDD doc | Module | Section |
| --- | --- | --- |
| [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md) | Movement, Interaction, Combat, Inventory (designed, not built) | [_Movement_Module](Movement/_Movement_Module.md#controller-context); weapon slots and backpack in [_Inventory_Module](Inventory/_Inventory_Module.md#player-inventory) |
| Minor Fauna ([_Mob_Roster](../GDD/03_Entities/Mobs/_Mob_Roster.md)) | Exploration | [Horde](Exploration/Horde.md) |
| Elemental Beasts and Apex Guardians ([_Mob_Roster](../GDD/03_Entities/Mobs/_Mob_Roster.md)) | Exploration | [Mob_AI](Exploration/Mob_AI.md) |
| Clients ([_Client_Roster](../GDD/03_Entities/NPCs/Clients/_Client_Roster.md)) | Orders | [_Orders_Module › Data](Orders/_Orders_Module.md#data) |
| Weapons and components ([_Item_List](../GDD/03_Entities/Items/_Item_List.md)) | Crafting | [_Crafting_Module](Crafting/_Crafting_Module.md#architecture--implementation-approaches) |
| Raws, leftovers and materials ([_Item_List](../GDD/03_Entities/Items/_Item_List.md#materials)) | Inventory (designed, not built: units, conditions, clocks), Core (values), Processing (data) | [_Inventory_Module](Inventory/_Inventory_Module.md#items-and-units), [_Core_Module](Core/_Core_Module.md#items-and-materials), [Tech_Tree_Data](Processing/Tech_Tree_Data.md) |
| Vessels and loose items ([_Prop_List › Gaps](../GDD/03_Entities/Props/_Prop_List.md#gaps)) | Inventory (designed, not built) | [_Inventory_Module › Items and Units](Inventory/_Inventory_Module.md#items-and-units), [The Scene Inventory](Inventory/_Inventory_Module.md#the-scene-inventory) |
| [E_Primordial_Catalyst](../GDD/03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) | Endgame | [_Endgame_Module](Endgame/_Endgame_Module.md#technical-specifications) |
| Workstations ([_Prop_List](../GDD/03_Entities/Props/_Prop_List.md)) | Processing; Crafting (bench); Endgame (crucible) | [_Processing_Module](Processing/_Processing_Module.md#stations), [Tech_Tree_Data](Processing/Tech_Tree_Data.md) |
| Links, stores, imps ([_Prop_List › Gaps](../GDD/03_Entities/Props/_Prop_List.md#gaps)) | Automation; stores in Interaction | [_Automation_Module](Automation/_Automation_Module.md), [_Interaction_Module](Interaction/_Interaction_Module.md#stores) |
| The Armoury ([_Prop_List › Gaps](../GDD/03_Entities/Props/_Prop_List.md#gaps)) | Progression | [_Progression_Module](Progression/_Progression_Module.md#the-armoury) |
| Doors, Exit Portal, Aether Chute | Exploration | [Door_Instances](Exploration/Door_Instances.md) |
| Resource nodes, harvest rigs | Exploration | [Resource_Nodes](Exploration/Resource_Nodes.md) |
| [E_Mailbox_Nexus](../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Orders | [_Orders_Module › Networking](Orders/_Orders_Module.md#networking) |
| [E_Void_Merchant](../GDD/03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md), [UI_Void_Merchant](../GDD/05_UI/Screens/UI_Void_Merchant.md) | Market, UI | [_Market_Module](Market/_Market_Module.md) |
| [L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md) | Progression | [_Progression_Module](Progression/_Progression_Module.md#gates); building floor in [_Automation_Module](Automation/_Automation_Module.md#floors-and-pieces) |
| Realms ([_World_Map](../GDD/04_Locations/_World_Map.md)) | Exploration | [Realm_Loading](Exploration/Realm_Loading.md) |
| [UI_Backpack](../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../GDD/05_UI/Hud/UI_Weapon_Slots.md) | Inventory (designed, not built: state and intents), UI (views) | [_Inventory_Module](Inventory/_Inventory_Module.md#player-inventory), [_UI_Module › Backpack](UI/_UI_Module.md#backpack), [Weapon Slots](UI/_UI_Module.md#weapon-slots) |
| [UI_Interaction_Prompt](../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | Interaction (what a target offers), UI (view) | [_Interaction_Module](Interaction/_Interaction_Module.md#events), [_UI_Module](UI/_UI_Module.md#interaction-prompt) |
| All other `UI_` docs ([_UI_Flow](../GDD/05_UI/_UI_Flow.md)) | UI | [_UI_Module](UI/_UI_Module.md) |

## Features

| Feature | Modules |
| --- | --- |
| [F01_Commissions](../GDD/01_Features/F01_Commissions.md) | Orders, Progression, UI |
| [F02_Weapon_Crafting](../GDD/01_Features/F02_Weapon_Crafting.md) | Processing, Automation, Crafting, Interaction, Inventory (designed, not built), UI |
| [F03_Expeditions](../GDD/01_Features/F03_Expeditions.md) | Exploration, Combat, Interaction, Inventory (designed, not built), Movement |
| [F04_Combat](../GDD/01_Features/F04_Combat.md) | Combat, Movement, Exploration (mobs) |
| [F05_Shop_Progression](../GDD/01_Features/F05_Shop_Progression.md) | Progression, Market, Automation (building) |
| [F06_Uber_Weapon](../GDD/01_Features/F06_Uber_Weapon.md) | Endgame, Processing |
| [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md) | Networking (every module's Networking section) |

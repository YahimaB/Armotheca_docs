---
id: _Module_Map
type: map
status: Draft
---

# Module Map

> **Overview:** [Technical Overview](Technical_Overview.md) · **Architecture:** [_Architecture_Map](Architectures/_Architecture_Map.md) · **Naming:** [Assets Naming §3](../Guidelines/Assets_Naming.md)

Each module is one `Armotheca.<Module>` namespace, one assembly (`Scripts/<Module>/Armotheca.<Module>.asmdef`) and one folder here, named like its GDD system.

On the `rebuild` branch a module is listed here when it is back ([Rebuild_Plan](../Development_Phases/Rebuild_Plan.md#the-order)).

## Modules

| Module | Namespace | GDD system | Doc | Depends on |
| --- | --- | --- | --- | --- |
| Core | `Armotheca.Core` | — | [_Core_Module](Core/_Core_Module.md) | — |
| Networking | `Armotheca.Networking` | — | [_Networking_Module](Networking/_Networking_Module.md) | Core |
| Movement | `Armotheca.Movement` | [Movement](../GDD/02_Systems/Movement/_Movement_System.md) | [_Movement_Module](Movement/_Movement_Module.md) | Core |

`Depends on` lists the modules each assembly references. Layers, ports and the rules for adding a dependency: [Module_Architecture](Architectures/Module_Architecture.md#2-module-layers). The steps for a new module: [Adding a Module](Architectures/Module_Architecture.md#adding-a-module).

Not back: Interaction, Inventory, Crafting, Combat, Progression, Processing, Automation, Orders, Market, Exploration, Endgame, Feedback, UI. A row returns with its module.

## Entities and UI

Where each GDD entity, location and screen is implemented.

| GDD doc | Module | Section |
| --- | --- | --- |
| [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md) | Movement | [_Movement_Module › The Player Character](Movement/_Movement_Module.md#the-player-character) |

Not back: every other entity, every location and every screen. A row returns with its doc. Which modules build a feature returns as a table with the first feature doc.

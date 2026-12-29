---
id: _Module_Map
type: map
status: Draft
---

# Module Map

> **Overview:** [Technical Overview](Technical_Overview.md) · **Architecture:** [_Architecture_Map](Architectures/_Architecture_Map.md) · **Naming:** [Assets Naming §3](../Guidelines/Assets_Naming.md)

Each module is one `Armotheca.<Module>` namespace, one assembly (`Scripts/<Module>/Armotheca.<Module>.asmdef`) and one folder here, named like its GDD system.

On the `rebuild` branch a module is listed here when it is back ([Rebuild_Plan](../Development_Phases/Rebuild_Plan.md#the-order)). Two are.

## Modules

| Module | Namespace | GDD system | Doc | Depends on |
| --- | --- | --- | --- | --- |
| Core | `Armotheca.Core` | — | [_Core_Module](Core/_Core_Module.md) | — |
| Networking | `Armotheca.Networking` | — | [_Networking_Module](Networking/_Networking_Module.md) | Core |

`Depends on` lists the modules each assembly references. Layers, ports and the rules for adding a dependency: [Module_Architecture](Architectures/Module_Architecture.md#2-module-layers). The steps for a new module: [Adding a Module](Architectures/Module_Architecture.md#adding-a-module).

Not back:

- **Every other module:** Movement, Interaction, Inventory, Crafting, Combat, Progression, Processing, Automation, Orders, Market, Exploration, Endgame, Feedback, UI. A row returns with its module.
- **Where each GDD entity, location and screen is implemented, and which modules build a feature:** none of these docs is back. The tables return with the first doc they name.

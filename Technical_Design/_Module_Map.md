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
| Interaction | `Armotheca.Interaction` | [Interaction](../GDD/02_Systems/Interaction/_Interaction_System.md) | [_Interaction_Module](Interaction/_Interaction_Module.md) | Core, Movement, Inventory |
| Inventory | `Armotheca.Inventory` | [Inventory](../GDD/02_Systems/Inventory/_Inventory_System.md) | [_Inventory_Module](Inventory/_Inventory_Module.md) with its topic [Items](Inventory/Items.md) | Core |
| Crafting | `Armotheca.Crafting` | [Crafting](../GDD/02_Systems/Crafting/_Crafting_System.md) | [_Crafting_Module](Crafting/_Crafting_Module.md) | Core, Inventory |
| Processing | `Armotheca.Processing` | [Processing](../GDD/02_Systems/Processing/_Processing_System.md) | [_Processing_Module](Processing/_Processing_Module.md) | Core, Inventory, Interaction, Crafting, Progression |
| Progression | `Armotheca.Progression` | [Progression](../GDD/02_Systems/Progression/_Progression_System.md) | [_Progression_Module](Progression/_Progression_Module.md) | Core, Networking, Inventory, Interaction, Crafting |
| Orders | `Armotheca.Orders` | [Orders](../GDD/02_Systems/Orders/_Orders_System.md) | [_Orders_Module](Orders/_Orders_Module.md) | Core, Inventory, Interaction, Crafting, Processing, Progression |
| Building | `Armotheca.Building` | [Building](../GDD/02_Systems/Building/_Building_System.md) | [_Building_Module](Building/_Building_Module.md) | Core, Movement, Inventory, Interaction, Processing, Progression |
| Transport | `Armotheca.Transport` | [Transport](../GDD/02_Systems/Transport/_Transport_System.md) | [_Transport_Module](Transport/_Transport_Module.md) | Core, Movement, Inventory, Interaction, Processing, Building |
| UI | `Armotheca.UI` | — ([_UI_Flow](../GDD/05_UI/_UI_Flow.md)) | [_UI_Module](UI/_UI_Module.md) | Core, Networking, Movement, Interaction, Inventory, Crafting, Processing, Progression, Orders, Building, Transport |

`Depends on` lists the modules each assembly references. Layers, ports and the rules for adding a dependency: [Module_Architecture](Architectures/Module_Architecture.md#2-module-layers). The steps for a new module: [Adding a Module](Architectures/Module_Architecture.md#adding-a-module).

Building and Transport are the two parts of the Automation of `master`.

Not back: Combat, Exploration, Endgame, Feedback. A row returns with its module. `Market` of `master` does not return: the merchant is a part of Progression ([_Progression_Module › Architecture](Progression/_Progression_Module.md#architecture--implementation-approaches)).

## Entities and UI

Where each GDD entity, location and screen is implemented.

| GDD doc | Module | Section |
| --- | --- | --- |
| [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md) | Movement, Interaction, Inventory | [_Movement_Module › The Player Character](Movement/_Movement_Module.md#the-player-character); what it reaches for in [_Interaction_Module › Targeting](Interaction/_Interaction_Module.md#targeting); what it has in [_Inventory_Module › Player Inventory](Inventory/_Inventory_Module.md#player-inventory) |
| [_Item_List](../GDD/03_Entities/Items/_Item_List.md) | Core (the definitions and the catalog), Inventory (the rules) | [Items › Data](Inventory/Items.md#data) |
| [UI_Interaction_Prompt](../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | Interaction (what a target offers), UI (view) | [_Interaction_Module › Events](Interaction/_Interaction_Module.md#events), [_UI_Module › Interaction Prompt](UI/_UI_Module.md#interaction-prompt) |
| [UI_Backpack](../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../GDD/05_UI/Hud/UI_Weapon_Slots.md) | Inventory (the slots), UI (views) | [_Inventory_Module › Events](Inventory/_Inventory_Module.md#events), [_UI_Module › Backpack](UI/_UI_Module.md#backpack), [Weapon Slots](UI/_UI_Module.md#weapon-slots) |
| [_Prop_List › Stations](../GDD/03_Entities/Props/_Prop_List.md#stations) | Processing | [_Processing_Module › Data](Processing/_Processing_Module.md#data) |
| [UI_Station_Marker](../GDD/05_UI/World/UI_Station_Marker.md) | Processing (the state), UI (view) | [_Processing_Module › Jobs](Processing/_Processing_Module.md#jobs), [_UI_Module › Station Marker](UI/_UI_Module.md#station-marker) |
| Components and weapons ([E_Blade](../GDD/03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../GDD/03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../GDD/03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../GDD/03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../GDD/03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md), [E_Sword](../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md)) | Core (the values), Crafting (the rules) | [_Crafting_Module › Parts](Crafting/_Crafting_Module.md#parts), [Joining](Crafting/_Crafting_Module.md#joining) |
| [E_Assembly_Bench](../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md), [UI_Assembly_Bench](../GDD/05_UI/Screens/UI_Assembly_Bench.md), [UI_Station_Window](../GDD/05_UI/Screens/UI_Station_Window.md) | Processing (the stations and their slots), UI (the window) | [_Processing_Module › The Bench](Processing/_Processing_Module.md#the-bench), [Windows](Processing/_Processing_Module.md#windows), [_UI_Module › Station Window](UI/_UI_Module.md#station-window) |
| [UI_Timing_Bar](../GDD/05_UI/Hud/UI_Timing_Bar.md) | Interaction (the height of the bar), Processing (the strikes), UI (view) | [_Interaction_Module › Struck Holds](Interaction/_Interaction_Module.md#struck-holds), [_Processing_Module › Strikes](Processing/_Processing_Module.md#strikes), [_UI_Module › Timing Bar](UI/_UI_Module.md#timing-bar) |
| [UI_Weapon_Modifiers](../GDD/05_UI/Widgets/UI_Weapon_Modifiers.md) | Crafting (the modifiers), UI (the words) | [_Crafting_Module › Modifiers](Crafting/_Crafting_Module.md#modifiers), [_UI_Module › Names of Units](UI/_UI_Module.md#names-of-units) |
| [UI_Storage](../GDD/05_UI/Screens/UI_Storage.md) | Interaction (the storage and its moves), UI (view) | [_Interaction_Module › Storages](Interaction/_Interaction_Module.md#storages), [_UI_Module › Storage](UI/_UI_Module.md#storage) |
| [UI_Options](../GDD/05_UI/Screens/UI_Options.md) | Interaction (the options), UI (view) | [_Interaction_Module › The Three Inputs](Interaction/_Interaction_Module.md#the-three-inputs), [_UI_Module › Options](UI/_UI_Module.md#options) |
| Clients ([_Client_Roster](../GDD/03_Entities/NPCs/Clients/_Client_Roster.md): [E_Adventurers_Guild](../GDD/03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md), [E_City_Garrison](../GDD/03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md), [E_SOS_Dispatch](../GDD/03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md), [E_Arcane_Academy](../GDD/03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md), [E_Eccentric_Collectors](../GDD/03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md)) | Orders | [_Orders_Module › Data](Orders/_Orders_Module.md#data) |
| [E_Mailbox_Nexus](../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Orders | [_Orders_Module › The Mailbox](Orders/_Orders_Module.md#the-mailbox) |
| [UI_Letter_Commission_Board](../GDD/05_UI/Screens/UI_Letter_Commission_Board.md), [UI_Pinned_Letter](../GDD/05_UI/Hud/UI_Pinned_Letter.md), [UI_Mailbox_Marker](../GDD/05_UI/World/UI_Mailbox_Marker.md), [UI_Messages](../GDD/05_UI/Hud/UI_Messages.md) | Orders (the letters), UI (views) | [_Orders_Module › Events](Orders/_Orders_Module.md#events), [_UI_Module › Letter Board](UI/_UI_Module.md#letter-board), [Pinned Letter](UI/_UI_Module.md#pinned-letter), [Mailbox Marker](UI/_UI_Module.md#mailbox-marker), [Messages](UI/_UI_Module.md#messages) |
| [UI_Treasury](../GDD/05_UI/Hud/UI_Treasury.md) | Progression (the numbers), UI (view) | [_Progression_Module › The Treasury](Progression/_Progression_Module.md#the-treasury), [_UI_Module › Treasury](UI/_UI_Module.md#treasury) |
| [UI_Technology_Tree](../GDD/05_UI/Screens/UI_Technology_Tree.md), [UI_Lectern_Marker](../GDD/05_UI/World/UI_Lectern_Marker.md) | Progression (the tree and the Armoury), UI (views) | [_Progression_Module › Research](Progression/_Progression_Module.md#research), [The Armoury](Progression/_Progression_Module.md#the-armoury), [_UI_Module › Technology Tree](UI/_UI_Module.md#technology-tree) |
| [E_Void_Merchant](../GDD/03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md), [UI_Void_Merchant](../GDD/05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../GDD/05_UI/World/UI_Merchant_Marker.md) | Progression (the goods and the sale), UI (views) | [_Progression_Module › The Merchant](Progression/_Progression_Module.md#the-merchant), [_UI_Module › Merchant](UI/_UI_Module.md#merchant) |
| [UI_Saved_Workshops](../GDD/05_UI/Screens/UI_Saved_Workshops.md) | Core (the files), UI (view) | [_Core_Module › Saving](Core/_Core_Module.md#saving), [_UI_Module › Saved Workshops](UI/_UI_Module.md#saved-workshops) |
| [UI_Building_Menu](../GDD/05_UI/Screens/UI_Building_Menu.md), [UI_Placement_Preview](../GDD/05_UI/World/UI_Placement_Preview.md) | Building (the pieces, the price, the preview), UI (the menu) | [_UI_Module › Building Menu](UI/_UI_Module.md#building-menu), [_Building_Module › The Preview](Building/_Building_Module.md#the-preview) |
| [UI_Lines](../GDD/05_UI/World/UI_Lines.md) | Transport | [_Transport_Module › The View](Transport/_Transport_Module.md#the-view) |
| [_Item_List › Helpers](../GDD/03_Entities/Items/_Item_List.md#helpers) | Processing (how they are made, the imp), Transport (setting them, the lines) | [_Processing_Module › Imps](Processing/_Processing_Module.md#imps), [_Transport_Module](Transport/_Transport_Module.md) |
| All other `UI_` docs ([_UI_Flow](../GDD/05_UI/_UI_Flow.md)) | UI | [_UI_Module](UI/_UI_Module.md) |

Not back: every other entity, every location and the screens of later systems. A row returns with its doc.

## Features

| Feature | Modules |
| --- | --- |
| [F01_Commissions](../GDD/01_Features/F01_Commissions.md) | Orders (the letters), Progression (the treasury), Processing (what can be made), Interaction (handing a weapon over), UI |
| [F02_Weapon_Crafting](../GDD/01_Features/F02_Weapon_Crafting.md) | Crafting (the rules of parts, weapons and modifiers), Processing (the stations and the bench), Inventory and Interaction (carrying and using), Building (which stations stand, and where), Transport (the helpers and their lines), UI |
| [F05_Shop_Progression](../GDD/01_Features/F05_Shop_Progression.md) | Progression (research, the merchant, the treasury), Inventory (the larger backpack), Building (what can be built), Core (saving, with a part in every module that keeps something), UI |
| [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md) | Networking (the session and the lobby), UI (their screens), and every module's Networking section |

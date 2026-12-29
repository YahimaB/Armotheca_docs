---
id: _Inventory_Module
type: module
module: Inventory
namespace: Armotheca.Inventory
status: Draft
---

# Inventory Module

> **Design:** [_Inventory_System](../../GDD/02_Systems/Inventory/_Inventory_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

> **Designed on 2026-12-29, not built.** There is no `Armotheca.Inventory` assembly and no code in that namespace. Until it is built, the code lives where the [Scope](#scope) table says, mostly in Core, Interaction, Processing and Automation.

**Contents:** [Scope](#scope) · [Intended Shape](#intended-shape) · [What Building It Touches](#what-building-it-touches) · [Open Technical Questions](#open-technical-questions)

## Scope

The right column is where the code is described **today**. Those docs describe the build, which is behind the design in places: hands that hold an item, imps and links instead of pixies and nixies, no input buffers, more conditions ([Implementation_Status](../../Development_Phases/Implementation_Status.md)).

The module covers the four docs of the Inventory system. The inventories of stations, stores and lines are designed in Processing ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)); they would use this module and not be part of it.

| GDD doc | Code today |
| --- | --- |
| [M_Inventory](../../GDD/02_Systems/Inventory/M_Inventory.md) | No single place. The closest is the list of material holders in [_Interaction_Module › The Material Clock](../Interaction/_Interaction_Module.md#the-material-clock). Places at a station: [_Processing_Module › Stations](../Processing/_Processing_Module.md#stations) and [Fires](../Processing/_Processing_Module.md#fires). On the way: [_Automation_Module › Imps](../Automation/_Automation_Module.md#imps) and [Links](../Automation/_Automation_Module.md#links) |
| [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) | Item and material types, states: [_Core_Module › Items and Materials](../Core/_Core_Module.md#items-and-materials). Containers and vessels: [_Interaction_Module › Vessels](../Interaction/_Interaction_Module.md#vessels) |
| [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) | Pure rules of conditions and clocks: [_Core_Module › Items and Materials](../Core/_Core_Module.md#items-and-materials). At a station: [_Processing_Module › Material Rules](../Processing/_Processing_Module.md#material-rules). Ending the clocks: [_Interaction_Module › The Material Clock](../Interaction/_Interaction_Module.md#the-material-clock). Spilling, piles and the burst: [Vessels](../Interaction/_Interaction_Module.md#vessels). Blasting Powder beside a fire: [_Automation_Module › Neighbours](../Automation/_Automation_Module.md#neighbours) |
| [M_Inventory_Player](../../GDD/02_Systems/Inventory/M_Inventory_Player.md) | Weapon slots and backpack, and the hands the design no longer has: [_Interaction_Module › Player Components](../Interaction/_Interaction_Module.md#player-components). Vessels: [Vessels](../Interaction/_Interaction_Module.md#vessels). The supply hatch: [Door_Instances › Baskets and Hatches](../Exploration/Door_Instances.md#baskets-and-hatches) |

---

## Intended Shape

This is intent. No approach has been worked out or compared yet, and there is no reference code.

- **One abstraction, an inventory:** a place that holds items and says the things of [M_Inventory › Inventories](../../GDD/02_Systems/Inventory/M_Inventory.md#inventories). Every row of [_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory) implements it: a player's weapon slots and backpack, the places at a station, a store, a pixie's wisp, a nixie's stream and the floor of a room.
- **It references nothing above Core.** The design makes Inventory the base system: Interaction, Processing and Automation reference it, and it references none of them.
- **One owner for "where every item is".** Every item is in exactly one inventory, and moving it is one transfer from one inventory to another. The host already works this way for each transfer ([Gameplay_Architecture §4](../Architectures/Gameplay_Architecture.md#4-items-are-data)); the module makes it one piece of code.
- **One way to be saved and one way to be replicated,** instead of one per kind of place. Which inventories are saved is a design decision, not something this module settles.
- **An item stays a value.** `ItemValue` ([_Core_Module](../Core/_Core_Module.md#items-and-materials)) is what an inventory holds.

**What exists of it today:** `IMaterialHolder` lets `MaterialClock` and the neighbour rules read and replace the items of different places without knowing their kinds. It does not move, save or replicate an item, and not every place in the table is one.

---

## What Building It Touches

Taken from the module docs as they stand. "Gives up" follows from the intended shape; the exact cut is not designed.

| Module | Gives up | Keeps |
| --- | --- | --- |
| [Interaction](../Interaction/_Interaction_Module.md) | Holding items: hands, weapon slots and backpack (`PlayerCarrier`, `PlayerBackpack`), `ItemSocket`, `ItemTray`, `MaterialStore`, items on the floor (`WorldItem`), and the holder list of `MaterialClock` | Targeting, press and hold options, prompts |
| [Processing](../Processing/_Processing_Module.md) | Holding the units at a station: input tray, output socket, `LeftoverTray`, `Hearth`, `ToolSlot` | Recipes, jobs, work steps, and what a station accepts |
| [Automation](../Automation/_Automation_Module.md) | Holding units on the way: an imp's load in `ImpState`, the units inside a pipe in `FloorLinks`; the stacks of a store in `FactorySave` | Floors, building, who carries what where, neighbours |
| [Crafting](../Crafting/_Crafting_Module.md), [Exploration](../Exploration/_Exploration_Module.md) | Holding items in props: the sockets of the Assembly Bench, the receiving baskets | What the bench assembles; doors and realms |
| [Core](../Core/_Core_Module.md) | Not decided, see [Open Technical Questions](#open-technical-questions) | The item types that other modules share |

- **Transport changes at the same time.** The design replaces imps and links with pixies and nixies ([M_Material_Transport](../../GDD/02_Systems/Processing/M_Material_Transport.md)), so wisps and streams would be written as inventories from the start instead of moving the imps' code.
- **A running job has no place of its own today:** its units stay on the input tray with their clocks cleared ([Material Rules](../Processing/_Processing_Module.md#material-rules)). The design counts the job and the input buffer as two inventories.
- **The hearth counts jobs today, not pieces:** Charcoal becomes jobs when it arrives ([Fires](../Processing/_Processing_Module.md#fires)). As an inventory it has to hold the pieces themselves.
- **Raws on the hall's shelves are numbers today** (`WorkshopStorage`, [Stores](../Interaction/_Interaction_Module.md#stores)). The receiving baskets in Exploration work the same way ([Baskets and Hatches](../Exploration/Door_Instances.md#baskets-and-hatches)).

---

## Open Technical Questions

- **Its place among the layers.** Interaction, Processing and Automation would all reference it, so it has to lie below Interaction ([Module_Architecture §3](../Architectures/Module_Architecture.md#3-dependency-rules)). But `ItemSocket` takes and gives through `IInteractor`, and `PowderCarrier` reads the player's movement, so those parts cannot move down as they are.
- **Material rules:** do `MaterialRules` and `ItemCatalog` move here from Core, or stay because modules that need no inventory use them?
- **Counted units:** the design lets a slot hold several units of one material, but units in a store can carry clocks that end at different times. Whether a slot keeps a number or a list of `ItemValue`s is not worked out.
- **Other props that hold items:** the Weapon Rack, the mailbox and the Aether Chute. The module docs name `ItemSocket` and `ItemTray` as what they are built from, but do not describe each one closely enough to say what would move.
- **Replication:** hands are a `SyncVar` today, slots a `SyncList`, a loose item is a networked object of its own. Which one form serves all of them is not worked out.

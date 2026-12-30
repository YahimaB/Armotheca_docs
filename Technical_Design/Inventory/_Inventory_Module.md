---
id: _Inventory_Module
type: module
module: Inventory
namespace: Armotheca.Inventory
status: Draft
---

# Inventory Module

> **Design:** [_Inventory_System](../../GDD/02_Systems/Inventory/_Inventory_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

The module holds what an item is. Inventories are not back, so it has no component, no service and no state yet: its doc is this page and one topic ([Waits for Later Steps](#waits-for-later-steps)).

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) | [Items](Items.md) |
| [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) | [Items › Material Conditions](Items.md#material-conditions), [Clocks](Items.md#clocks), [Mishaps](Items.md#mishaps), and the clock of a stack in [Stacks](Items.md#stacks) |
| [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) | [Items › Data](Items.md#data) |

- [Items](Items.md): what a unit and a stack are in code: kinds, material states, containers, conditions, the pure rules of the clock and of stacks, the definitions and how a unit is shown.

## Unity C# Reference Code

The files of `Assets/_Project/Scripts/Inventory` that belong to items are in the table of [Items](Items.md#unity-c-reference-code). The module's own:

| File | What it holds |
| --- | --- |
| `Inventory/InventorySessionInstaller.cs` | Registers for the session: the material settings, the white-block shapes and the presenter of items |
| `Inventory/Armotheca.Inventory.asmdef` | The assembly of the module; references Core and VContainer |

## Waits for Later Steps

What the module holds in the design of `master` and not here. All of it returns with Inventory, the next step ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)), in the shape the design then has.

- **The inventories of the design** ([_Inventory_System › Waits](../../GDD/02_Systems/Inventory/_Inventory_System.md#waits-for-later-steps)): their types, the object a loose unit is in the world, and the presses that take and give.
- **Moving a unit** from one inventory to another, on the host.
- **Starting, holding up and ending clocks:** the service that calls the rules of [Items › Clocks](Items.md#clocks) for every stack, by the inventory it lies in. Before two stacks join it settles what has run out and starts or clears both clocks ([Items › Stacks](Items.md#stacks)).
- **Slots:** what holds an `ItemStack`, which stacks an inventory takes, and merging two stacks that lie in one.
- **Events** for what the backpack and the weapon slots show.

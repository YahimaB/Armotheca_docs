---
id: M_Inventory
type: mechanic
system: Inventory
status: Draft
---

# Inventory

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module › Inventories](../../../Technical_Design/Inventory/_Inventory_Module.md#inventories), [Moving](../../../Technical_Design/Inventory/_Inventory_Module.md#moving), [The Scene Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#the-scene-inventory)

## Summary

An inventory is a place that holds units of items ([M_Item](M_Item.md)). It has one purpose, a slot count and an item filter, and it belongs to one owner: a scene, a player, a mob, a node, a station, a storage, a pixie or a nixie. An owner can have several, and all inventories follow the same rules for moving a unit.

**Contents:** [Inventories](#inventories) · [The Scene Inventory](#the-scene-inventory) · [Moving an Item](#moving-an-item) · [When an Inventory Goes Away](#when-an-inventory-goes-away)

## Inventories

An inventory is a number of slots with one purpose, and its name says it: the backpack of a player, the fuel of a station. Whoever needs more than one purpose has more than one inventory: a player has two, the weapon slots and the backpack. All inventories share this one model, so a player always knows where a thing is, and a rule learned at one of them holds at every other.

Every unit is in exactly one inventory at any moment: never in two, and never nowhere. Who has which inventories, and where each is described: [_Inventory_System › Every Inventory](_Inventory_System.md#every-inventory).

### Slots

- **A slot holds one stack** ([M_Item › Stacks](M_Item.md#stacks)): one unit, or as many equal units as the stack size of their item allows.
- **The slot count is how many stacks an inventory holds.**
- **An inventory has room for a unit** while a stack of equal units in it is not full, or a slot is free. Without room it takes nothing more.

### Item Filter

- **The filter says which items an inventory takes,** and it refuses every other.
- **A filter picks by what an item is:** its kind, such as a weapon or a helper; its material state, such as a paste; whether it is a raw; or the very item, such as a sword. A unit of a material is the same material whatever its conditions.
- **A filter may differ from slot to slot,** so one inventory can keep a slot for each kind it takes.
- **A filter that takes anything** is a filter too: an inventory may take every item.
- **An inventory may keep to its first material** besides: the material that is put in first is all it takes, whatever its conditions, until it is empty again (an example: [M_Material_Storage › Keeping to One Material](M_Material_Storage.md#keeping-to-one-material)).

### What Its Owner Adds

The slot count and the filter are the two values of every inventory with slots. Whatever owns an inventory gives them in its own doc, and says three more things there:

| It says | Meaning |
| --- | --- |
| Whether a clock runs in it | A clock runs in an inventory unless its owner says that it is held up there ([M_Item_Conditions › When the Clock Runs](M_Item_Conditions.md#when-the-clock-runs)) |
| Who puts in and who takes out | A player or the owner by itself ([Who Moves an Item](#who-moves-an-item)) |
| What becomes of its units when it goes | They fall into the scene inventory beside it, or they go with its owner ([When an Inventory Goes Away](#when-an-inventory-goes-away)) |

## The Scene Inventory

The scene inventory holds every unit that lies loose in a scene. It is the one inventory without slots, and the one that belongs to no player and no thing. A unit gets into it when it is dropped or when it comes out beside the thing that could not keep it.

- **It has no slot count and no filter:** it holds any unit, and it is never full.
- **What lies there is a loose stack:** one unit, or several equal ones together.
- **A unit that lands joins a loose stack of equal units close by,** if that stack has room. Otherwise it lies as a stack of its own. So units dropped one after the other in one place are one stack again.
- **A unit of a material lies there in its material container,** and its clock runs ([M_Item › Material Containers](M_Item.md#material-containers)).
- **Only a player takes from the scene inventory.** Nothing else picks a loose unit up.
- **Some things do not last there** ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).
- **A scene that is gone takes its inventory with it.**

## Moving an Item

A unit changes its place in one step, and only to slots that take it.

### Who Moves an Item

- **A player,** who takes units into the backpack and gives them out of it ([M_Inventory_Player › Taking and Putting](M_Inventory_Player.md#taking-and-putting)).
- **The owner of an inventory,** by itself, between its own inventories or into the scene inventory.
- **A pixie or a nixie,** from the station or the storage it sits on to the one its line leads to ([M_Material_Transport](../Transport/M_Material_Transport.md)).

### When a Move Happens

How many units a player moves at once is the rule of the buttons: [M_Targeting › A Press](../Interaction/M_Targeting.md#a-press) and [A Hold](../Interaction/M_Targeting.md#a-hold), and in the window of a storage [M_Material_Storage › The Window](M_Material_Storage.md#the-window).

- **A unit moves only to an inventory whose filter takes it and that has room for it.** Otherwise it stays where it is: nothing is lost because something was full.
- **A unit taken out of a stack** leaves the rest of the stack where it is.
- **It goes onto a stack of equal units first,** and into a free slot only when no such stack has room.
- **Of several units that move at once, those that fit move.** The rest stay where they were.
- **Two stacks may change places in one step,** where each inventory takes the other's stack.
- **When two reach for the same unit at the same moment,** one gets it, and nothing changes for the other.

What moving does to a clock: [M_Item_Conditions › The Clock of a Stack](M_Item_Conditions.md#the-clock-of-a-stack).

## When an Inventory Goes Away

What becomes of the units of an inventory that goes is decided by its owner, in its own doc: they go into the scene inventory beside where it was, or they go with the thing that owns the inventory. Only the scene inventory has nowhere to put its units: they go with the scene.

## Tunable Parameters

Every inventory with slots has the first two. Values: [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) for a player, [Storage](../../06_Balancing/Inventory.md#storage) for a storage; for every other one, the sheet of its owner. The scene inventory has the others: [Inventory › Scene Inventory](../../06_Balancing/Inventory.md#scene-inventory).

| Parameter | Meaning |
| --- | --- |
| Slot count | How many stacks the inventory holds |
| Item filter | Which items the inventory takes |
| Joining distance | How close a loose stack of equal units has to lie for a unit that lands to join it |
| Taking a loose stack | How long the hold takes that takes a whole loose stack |

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Item](M_Item.md): what an inventory holds.
- [M_Item_Conditions](M_Item_Conditions.md): the clock that runs in an inventory or is held up there.

## Used By

- [M_Inventory_Player](M_Inventory_Player.md): the inventories of a player.
- [M_Material_Storage](M_Material_Storage.md): the inventory of a storage.
- [M_Material_Processing](../Processing/M_Material_Processing.md): the inventories of a station.
- [M_Targeting](../Interaction/M_Targeting.md): the press and the hold that move units at a target.
- [M_Helpers](../Transport/M_Helpers.md), [M_Material_Transport](../Transport/M_Material_Transport.md): the places where helpers sit, and the cargo of a pixie and a nixie.

## Waits for Later Steps

What the design of inventories holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The scenes besides the workshop** (a void room, a realm), and that what lay loose in a realm is gone with it: with Exploration.
- **Loose units that come out of something:** what a mob drops and what a node gives, each with its system.

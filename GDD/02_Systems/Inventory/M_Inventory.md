---
id: M_Inventory
type: mechanic
system: Inventory
status: Draft
---

# Inventory

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module › Inventories](../../../Technical_Design/Inventory/_Inventory_Module.md#inventories)

## Summary

An inventory is a place that holds units of items ([M_Item](M_Item.md)). Every place that holds them is one of the seven inventories of the game, and each belongs to one owner: a scene, a player, a mob, a node, a station, a store, a pixie or a nixie. An inventory is made of groups of slots, each with a slot count and an item filter, and all inventories follow the same rules for moving a unit.

**Contents:** [Inventories](#inventories) · [The Scene Inventory](#the-scene-inventory) · [Moving an Item](#moving-an-item) · [When an Inventory Goes Away](#when-an-inventory-goes-away)

## Inventories

An inventory is one or more groups of slots that belong to one owner. A player inventory has two groups, the weapon slots and the backpack; a storage inventory has one. All inventories share this one model, so a player always knows where a thing is, and a rule learned at one of them holds at every other.

Every unit is in exactly one inventory at any moment: never in two, and never nowhere. Which inventories there are, and where each is described: [_Inventory_System › Every Inventory](_Inventory_System.md#every-inventory).

### Slots

- **A slot holds one unit** of an item ([M_Item › Units](M_Item.md#units)). A group that holds twelve units has twelve slots.
- **A group of slots has one purpose,** and its name says it: the input slots of a station, the backpack of a player.
- **The slot count is how many units a group holds.** A full group takes nothing more.

### Item Filter

- **The filter says which items a group takes,** and it refuses every other.
- **A filter picks by what an item is:** its kind, such as a weapon or a helper; its material state, such as a paste; or the very material, such as one ingredient of a recipe.
- **A filter may differ from slot to slot,** so one group can keep a slot for each kind it takes.
- **A filter may depend on what the group holds already.** A group can take any material of a state and then keep to the one that was put in first, until it is empty again. A unit is the same material when it is the same substance, whatever its conditions.
- **A filter that takes anything** is a filter too: a group may take every item.

### What Its Owner Adds

The slot count and the filter are the two values of every group of slots. Whatever owns an inventory gives them in its own doc, and says three more things there:

| It says | Meaning |
| --- | --- |
| Whether a clock runs in it | A clock runs in an inventory unless its owner says that it is held up there ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)) |
| Who puts in and who takes out | A player, the owner by itself, or a helper ([Who Moves an Item](#who-moves-an-item)) |
| What becomes of its units when it goes | They fall into the scene inventory beside it, or they travel with its owner ([When an Inventory Goes Away](#when-an-inventory-goes-away)) |

## The Scene Inventory

The scene inventory holds every unit that lies loose in a scene: the hall, a void room or a realm. It is the one inventory without slots, and the one that belongs to no player and no thing. A unit gets into it when it is dropped, when it comes out beside the thing that could not keep it, or when a player loses it.

- **It has no slot count and no filter:** it holds any unit, and it is never full.
- **A unit of a material lies there in its material container,** and its clock runs ([M_Item › Material Containers](M_Item.md#material-containers)).
- **Only a player takes from the scene inventory.** Nothing else picks a loose unit up.
- **Some things do not last there** ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).
- **A scene that is gone takes its inventory with it.** What lay loose in a realm is gone when the realm is.

## Moving an Item

A unit changes its place in one step, and only to slots that take it.

### Who Moves an Item

- **A player,** who takes a unit into the backpack and gives it out of the backpack ([M_Inventory_Player › Taking and Putting](M_Inventory_Player.md#taking-and-putting)).
- **The owner of an inventory,** by itself, between its own groups of slots or into the scene inventory.
- **A helper,** from the inventory it is set on to another.

### When a Move Happens

- **A unit moves only to a group whose filter takes it and that has a free slot.** Otherwise it stays where it is: nothing is lost because something was full.
- **Two units may change places in one step,** where each group takes the other's unit.
- **When two reach for the same unit at the same moment,** one gets it, and nothing changes for the other.

## When an Inventory Goes Away

What an inventory held is not lost with it. The units go into the scene inventory beside where it was, or they travel with the thing that owns the inventory. Which of the two, each owner says in its own doc. Only the scene inventory has nowhere to put its units: they go with the scene.

## Tunable Parameters

Every group of slots has these two. Values: [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) for a player; for every other inventory, the sheet of its owner.

| Parameter | Meaning |
| --- | --- |
| Slot count | How many units the group holds |
| Item filter | Which items the group takes |

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Item](M_Item.md): what an inventory holds.
- [M_Item_Conditions](M_Item_Conditions.md): the clock that runs in an inventory or is held up there.

## Used By

- [M_Inventory_Player](M_Inventory_Player.md): the player inventory.
- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

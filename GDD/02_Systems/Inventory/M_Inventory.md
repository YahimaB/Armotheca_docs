---
id: M_Inventory
type: mechanic
system: Inventory
status: Draft
---

# Inventory

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Summary

An inventory is a place that holds items ([M_Item](M_Item.md)). Every place that holds items is one, whoever owns it: a player, a station, a line or a room. An inventory is told by two things, how many slots it has and which items it takes, and all inventories follow the same rules for moving an item.

**Contents:** [Inventories](#inventories) · [The Floor](#the-floor) · [Moving an Item](#moving-an-item) · [When an Inventory Goes Away](#when-an-inventory-goes-away)

## Inventories

An inventory is a number of slots with a filter on what goes into them. All inventories share this one model, so a player always knows where a thing is, and a rule learned at one of them holds at every other.

### Slots

- **A slot holds one unit** of an item ([M_Item › Units](M_Item.md#units)). An inventory that holds twelve units has twelve slots.
- **The slot count is how many units an inventory holds.** A full inventory takes nothing more.

### Item Filter

- **The filter says which items an inventory takes,** and it refuses every other.
- **A filter picks by what an item is:** its kind, such as a weapon or a helper; its state, such as a paste; or the very material, such as one ingredient of a recipe.
- **A filter may depend on what the inventory holds already.** An inventory can take any material of a state and then keep to the one that was put in first, until it is empty again.
- **A filter that takes anything** is a filter too: an inventory may take every item.

### What Its Owner Adds

The slot count and the filter are the two values of every inventory. Whatever owns an inventory gives them in its own doc, and says three more things there:

| It says | Meaning |
| --- | --- |
| Whether a clock runs in it | A clock runs in an inventory unless its owner says that it is held up there ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)) |
| Who puts in and who takes out | A player, the owner by itself, or a helper |
| What becomes of its items when it goes | They fall to the floor beside it, or they travel with its owner ([When an Inventory Goes Away](#when-an-inventory-goes-away)) |

Which inventories there are, and where each is described: [_Inventory_System › Every Inventory](_Inventory_System.md#every-inventory).

## The Floor

The floor is the one inventory that belongs to nobody. The floor of a room holds every item that lies loose in it: a drop, a unit that came out beside the thing that could not keep it, something a player dropped or lost.

- **It has no slot count and no filter:** it holds any item, and it is never full.
- **A unit of a material on the floor is in its material container,** and its clock runs there ([M_Item › Material Containers](M_Item.md#material-containers)). Powder is the exception: it lies as a pile.
- **Only a player takes from the floor.** Nothing else picks a loose item up.
- **Some things do not last on the floor** ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

## Moving an Item

An item changes its inventory in one step, and only to an inventory that takes it.

### Who Moves an Item

- **A player,** who takes an item into the backpack and gives it out of the backpack ([M_Inventory_Player › Taking and Putting](M_Inventory_Player.md#taking-and-putting)).
- **The owner of an inventory,** by itself, between its own inventories.
- **A helper,** from the inventory it is set on to another.

### When a Move Happens

- **An item moves whole,** from one inventory to another. There is no half of an item on the way.
- **An item moves only to an inventory whose filter takes it and that has a free slot.** Otherwise it stays where it is: nothing is lost because something was full.
- **When two reach for the same item at the same moment,** one gets it, and nothing changes for the other.

## When an Inventory Goes Away

What an inventory held is not lost with it. The items go to the floor beside where it was, or they travel with the thing that owns the inventory. Which of the two, each owner says in its own doc.

## Tunable Parameters

Every inventory has these two. Values: [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) for a player; for every other inventory, the sheet of its owner.

| Parameter | Meaning |
| --- | --- |
| Slot count | How many items the inventory holds |
| Item filter | Which items the inventory takes |

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Item](M_Item.md): what an inventory holds.
- [M_Item_Conditions](M_Item_Conditions.md): the clock that runs in an inventory or is held up there.

## Used By

- [M_Inventory_Player](M_Inventory_Player.md): the inventories of a player.
- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

---
id: M_Item
type: mechanic
system: Inventory
status: Draft
---

# Items

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [Items](../../../Technical_Design/Inventory/Items.md)

## Summary

An item is the one kind of thing an inventory holds. This doc says what an item is, how items are counted in units, how equal units lie together as a stack, which state a material is in, and what a material is kept and carried in.

**Contents:** [Items](#items) · [Units](#units) · [Stacks](#stacks) · [Material States](#material-states) · [Material Containers](#material-containers)

## Items

An item is anything an inventory can hold ([_Item_List](../../03_Entities/Items/_Item_List.md)): an Iron Ingot, a Blade, a pixie. Items are what the team gathers, makes, moves and delivers, so every other system reads them.

### Kinds of Items

- a material: a raw, a made material or a leftover. Only a material has a state, conditions and a clock ([Material States](#material-states), [M_Item_Conditions](M_Item_Conditions.md));
- a component or a weapon. Each is one item, whatever it is made from;
- a helper: an imp, a pixie or a nixie;
- a letter, which is one item, whatever it says;
- a catalyst.

What is built is not an item: a station or a storage stands in the world, and no inventory holds it.

## Units

A unit is one piece of an item, whatever the item is: one ingot, one Pot of resin, one Blade, one pixie. Everything that counts items counts in units: a recipe takes and gives whole units, and a stack is so many of them. Where these docs say that an item is taken, moved or dropped, they mean one unit of it, also where it lies in a stack.

### Rules for Every Unit

- **A unit is always in an inventory,** in exactly one, and it lies in one slot there, alone or in a stack ([M_Inventory](M_Inventory.md#inventories)).
- **A unit is whole.** There is no half of a unit, in a slot or on the way.
- **A unit ends in one of four ways:** it is used up to make something, it is delivered or destroyed on purpose, a mishap takes it ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)), or the scene it lies loose in is gone.

## Stacks

A stack is a number of equal units that lie together in one slot. It is why a slot is worth more than one unit, and why the units a team makes in a row do not fill an inventory one by one.

### Equal Units

Two units are equal when they are the same item, carry the same conditions, and are both lumps or both not ([M_Item_Conditions](M_Item_Conditions.md)). Only equal units lie in one stack: a Glowing Ingot does not stack with a plain Iron Ingot. An item that keeps what it was made from is equal only to one that was made from the same ([M_Quality › Equal Units](../Crafting/M_Quality.md#equal-units)): a Turned Shaft of Ebony does not stack with one of Willow.

How much time a unit has left does not make it another unit: units with different clocks stack ([M_Item_Conditions › The Clock of a Stack](M_Item_Conditions.md#the-clock-of-a-stack)).

### Stack Size

Every item has a stack size: how many units of it one stack holds ([Inventory › Stack Sizes](../../06_Balancing/Inventory.md#stack-sizes)). An item with a stack size of one does not stack.

## Material States

A material state is what a material is. It decides how the material is moved, where it is kept and what goes wrong with it ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)), so every new state is a new problem of moving and storing.

There are eight states. Seven of them are Shaped or Shapeless, and the eighth, Flame, is neither.

### Shaped

A Shaped material is a solid, or it is kept in a container of its own that gives it a shape ([Containers](#containers)). It is moved one unit at a time.

| State | Examples | Container |
| --- | --- | --- |
| Solid | Ore, ingot, timber, pelt, bone, crystal, plate, wire, an essence core | As is |
| Paste | Resin, amalgam, clay, slurry, glue, wax | Pot |
| Powder | Ash, flux, salts, soot, ground crystal, bone meal | Sack |
| Vapour | Smoke, steam, fumes, mist, breath | Jar |

Vapour is Shaped only once it is bound in its Jar. A vapour that is not bound drifts: it has no Jar and no vessel, it is neither Shaped nor Shapeless, nothing moves it, and no clock runs in it. The list marks the material that drifts ([_Item_List › Leftovers](../../03_Entities/Items/_Item_List.md#leftovers)).

### Shapeless

A Shapeless material flows and has no container of its own. It is moved as a flow, or by a player in its vessel ([Vessels](#vessels)).

| State | Examples | Vessel |
| --- | --- | --- |
| Essence | What is drawn out of an essence core: thinner than a liquid, heavier than a gas | Phial |
| Molten | Molten metal, molten glass, lava | Ladle |
| Liquid | Water, oil, sap, acid, quicksilver, an essence concentrate | Phial |

### A Frozen Liquid

A liquid that is frozen is a block: it is Shaped, it is moved like a solid and it needs no Phial, until it thaws. It is Cold, so it thaws when that condition fades ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)). A frozen block that is Sealed as well never thaws by itself and has to be thawed on purpose.

### Flame

Flame is fire, embers, arc and cold fire. It is neither Shaped nor Shapeless: a fire stays where it burns, and only an ember is carried, in an Ember Pot ([Vessels](#vessels)). No station makes an ember and no realm gives one: it is taken from a fire that burns ([_Item_List › Fire](../../03_Entities/Items/_Item_List.md#fire)).

## Material Containers

A material container is what a unit of a material that is not a solid is kept in and carried in. There are two kinds: a container of its own, which the unit keeps wherever it is, and a vessel, which it has only while a player carries it or it lies loose in a scene. Either is part of the unit, never an item of its own, and it is always there: nobody looks for an empty one, builds it or puts it away.

### Containers

A paste, a powder and bound smoke have a container of their own: a Pot, a Sack or a Jar. From the moment a unit is made it sits in its container, wherever it lies.

- **A container gives its material a shape.** A unit in its container is Shaped, so it is moved as a solid is.
- **A container holds one unit:** a stack of a paste is so many Pots.
- **A container stops nothing that runs in the material.** A paste in its Pot still sets, and bound smoke in its Jar still thins out ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)).
- **Only a powder gets out of its container.** Dropped, it lies on the floor as a pile ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

### Vessels

A vessel is what a player carries a unit in that has no container of its own, and what such a unit lies in on the floor: a Ladle for a molten metal, a Phial for a liquid or an essence, an Ember Pot for an ember.

- **Nothing else needs a vessel.** What is Shapeless stands open where it is made and kept, and it flows bare when it is moved.
- **A vessel comes and goes with its unit.** A player who takes a molten metal takes it in a Ladle, and giving the metal away leaves no Ladle behind: a vessel is a limit on how something is carried, never a thing to manage.

## Feedback

What a material container holds is seen from outside, on the floor and in the picture of its slot: the colour and the level in a Phial, the glow in a Ladle, the bulge of a Sack.

## Dependencies

- [M_Inventory](M_Inventory.md): the inventory every unit is in.

## Used By

- [M_Item_Conditions](M_Item_Conditions.md): the conditions that lie on a unit, its clock and its mishaps.
- [M_Inventory_Player](M_Inventory_Player.md): a slot of the backpack holds a stack, every unit in its material container.
- [M_Material_Storage](M_Material_Storage.md): the state of a material says which storage takes it.
- [M_Material_Processing](../Processing/M_Material_Processing.md): recipes take and give whole units.

## Waits for Later Steps

What the design of items holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **A helper that is set on a station or a perch** is part of it while it sits there, and an item again when a player takes it off: with Transport.
- **The systems that use items:** the helpers that carry with Transport; when the team gets each state with Research.
- **What makes two letters equal:** with Orders, which say what a letter says.
- **How a unit and what its container holds look:** with the art.

## Open Questions

- An essence is neither quite a liquid nor a gas, but it is carried and kept as a liquid is. Should it get a clock or a mishap of its own?

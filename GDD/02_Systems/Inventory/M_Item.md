---
id: M_Item
type: mechanic
system: Inventory
status: Draft
---

# Items

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Core_Module › Items and Materials](../../../Technical_Design/Core/_Core_Module.md#items-and-materials)

## Summary

An item is the one kind of thing an inventory holds. This doc says what an item is, how items are counted in units, which state a material is in, and what a material is kept and carried in.

**Contents:** [Items](#items) · [Units](#units) · [Material States](#material-states) · [Material Containers](#material-containers)

## Items

An item is anything an inventory can hold ([_Item_List](../../03_Entities/Items/_Item_List.md)): an Iron Ingot, a Blade, a pixie. Items are what the team gathers, makes, moves and delivers, so every other system reads them.

### Kinds of Items

- a material: a raw, a made material or a leftover;
- a component or a weapon;
- a helper: an imp, a pixie or a nixie;
- a letter or a catalyst.

What is built is not an item: a station or a store stands in the world, and no inventory holds it.

## Units

A unit is one piece of an item, whatever the item is: one ingot, one Pot of resin, one Blade, one pixie. Everything that counts items counts in units: a recipe takes and gives whole units, a slot holds one, and an inventory is full after so many. Where these docs say that an item is taken, moved or dropped, they mean one unit of it.

### Rules for Every Unit

- **One place at a time.** Every unit is in exactly one inventory at any moment: never in two, and never nowhere ([M_Inventory](M_Inventory.md)).
- **One unit, one slot.** A unit takes one slot of the inventory it is in, whatever item it is.
- **A unit is whole.** There is no half of a unit, in a slot or on the way.
- **Only a unit of a material has a state, a condition and a clock.** A component, a weapon, a helper, a letter and a catalyst have none ([M_Item_Conditions](M_Item_Conditions.md)).
- **A unit ends in one of four ways:** it is used up to make something, it is delivered or destroyed on purpose, a mishap takes it ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)), or the room it lies in is gone.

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

Vapour is Shaped only once it is bound in its Jar; loose smoke drifts off, and nothing moves it.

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

Flame is fire, embers, arc and cold fire. It is neither Shaped nor Shapeless: a fire stays where it burns, and only an ember is carried, in an Ember Pot ([Vessels](#vessels)).

## Material Containers

A material container is what a unit of a material that is not a solid is kept in and carried in. There are two kinds: a container of its own, which the unit keeps wherever it is, and a vessel, which it has only while a player carries it or it lies on the floor. Either is part of the unit, never an item of its own.

### Containers

A paste, a powder and bound smoke have a container of their own: a Pot, a Sack or a Jar. From the moment a unit is made it sits in its container, wherever it lies.

- **A container gives its material a shape.** A unit in its container is Shaped, so it is moved as a solid is.
- **A container belongs to its unit.** It is there from the moment the unit is made and gone when the unit is used.
- **A container holds one unit.**
- **A container stops nothing that runs in the material.** A paste in its Pot still sets, and bound smoke in its Jar still thins out ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)).
- **Only a powder gets out of its container.** Spilled or dropped, it lies on the floor as a pile ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

### Vessels

A vessel is a container too, but only for carrying. It is what a player carries a unit in that has no container of its own, and what such a unit lies in on the floor: a Ladle for a molten metal, a Phial for a liquid or an essence, an Ember Pot for an ember.

- **Nothing else needs a vessel.** What is Shapeless stands open where it is made and kept, and it flows bare when it is moved.
- **A material container is always there.** A player who takes a molten metal takes it in a Ladle, and giving the metal away leaves no Ladle behind. Nobody looks for an empty one, builds it or puts it away: it is a limit on how something is carried, never a thing to manage.

## Feedback

What a material container holds is seen from outside, on the floor and in the picture of its slot: the colour and the level in a Phial, the glow in a Ladle, the bulge of a Sack.

## Dependencies

- [M_Inventory](M_Inventory.md): the inventory every item is in.

## Used By

- [M_Item_Conditions](M_Item_Conditions.md): the conditions that lie on a unit, its clock and its mishaps.
- [M_Inventory_Player](M_Inventory_Player.md): a slot of the backpack holds a unit in its material container.
- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the stations that make each state and take units in their recipes.
- [M_Material_Transport](../Processing/M_Material_Transport.md): a pixie carries what is Shaped, and a nixie what is Shapeless.
- [M_Material_Storage](../Processing/M_Material_Storage.md): the stores each state waits in.
- [M_Research](../Progression/M_Research.md): when the team gets each state.
- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- An essence is neither quite a liquid nor a gas, but no rule tells it from a liquid yet: it has no clock and no mishap of its own, and it is carried and kept as a liquid is.

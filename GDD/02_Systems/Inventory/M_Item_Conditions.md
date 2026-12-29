---
id: M_Item_Conditions
type: mechanic
system: Inventory
status: Draft
---

# Item Conditions (Material Conditions, Clocks and Mishaps)

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [Items › Material Conditions](../../../Technical_Design/Inventory/Items.md#material-conditions)

## Summary

A unit of a material can carry conditions on top of its state ([M_Item › Material States](M_Item.md#material-states)). Some of what a unit is does not last: a condition fades, a paste sets, a frozen block thaws. This doc says what the conditions are, what time does to a unit, and what is left when it goes wrong.

**Contents:** [Material Conditions](#material-conditions) · [Clocks](#clocks) · [Mishaps](#mishaps)

## Material Conditions

A material condition is something laid on a material, on top of its state. A recipe can ask for it, and most conditions do not last, so a chain has to keep them alive on the way.

### What a Condition Is

A condition leaves the material the same material: an ingot that is Hot is still that ingot, and when the heat is gone it is the plain ingot again. A treatment that makes a new material is not a condition.

There are four conditions:

| Condition | What it means | How long it lasts |
| --- | --- | --- |
| Hot | Workable, glowing | It fades with time |
| Cold | Chilled or frozen; brittle, preserved | It fades with time |
| Charged | Holds energy | It fades with time |
| Sealed | Its other conditions no longer fade | For good: nothing takes a seal off |

### Why Conditions Matter

- **A recipe can ask for one.** A Blade is hammered from a blade metal that is Hot, and from no other.
- **They make the layout matter.** Three conditions fade with time ([Clocks](#clocks)), so what gives them has to stand near what needs them. A faded condition only costs the step again: the material is the plain one and gets its condition anew.
- **Sealing is the way out.** A Sealed material keeps its conditions, so it can travel as far as the team likes.

### Where Conditions Are Used

- **In recipes.** A recipe names the conditions its inputs carry and takes exactly those, apart from Sealed, which never gets in the way.
- **In the names of materials.** Most materials with a condition that the technology tree uses have a name and a row of their own: a Glowing Ingot is an Iron Ingot that is Hot, a Charged Shard is a Shard that is Charged ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). Where one has none, the recipe says it, as in "Cast Steel made Hot".
- **In weapon modifiers.** Some modifiers are made from such a material: Shock from a Charged Shard.

What lays each condition and when the team gets it is told by the docs that use conditions ([Used By](#used-by)).

### Exclusions

Hot and Cold exclude each other: the new one takes the place of the old one. The other conditions can lie on one material together.

## Clocks

A clock is the time a unit has left before it fades, sets, thins out or dies. It is why a material cannot wait anywhere for long, and why the way from where it is made to where it is needed has to be short.

### One Clock per Material

A material has one clock, and it runs out in one of four ways. No material of the tree has two of them at once, so a player watches one thing per item.

- A material that is Hot, Cold or Charged loses that condition. A frozen block is Cold, so it thaws on this clock ([M_Item › A Frozen Liquid](M_Item.md#a-frozen-liquid)).
- A paste and a molten metal set.
- Bound smoke thins out.
- An ember dies.

Blasting Powder is the one exception: what sets it off gives it a short clock of its own, and that one ends in a burst ([A Burst](#a-burst)).

### When the Clock Runs

The clock starts when the material leaves the place that made it so: for as long as it lies there, nothing runs. A Glowing Ingot stays Hot where it was heated; it starts to cool when a player takes it, goes on cooling in the backpack and loose in the scene, and is a plain Iron Ingot when its time is up. From then on it runs in every inventory, a backpack and the floor among them, with three exceptions:

- **An inventory that holds it up.** The owner of the inventory says which clock it holds up ([_Inventory_System › Every Inventory](_Inventory_System.md#every-inventory)). A clock that was held up starts anew when the material is taken out.
- **Anything Sealed.**
- **A material that is being used to make something.** Then its clock has stopped for good.

## Mishaps

A mishap costs time, not rare things. Only what the workshop can always make again is truly lost.

| What happened | What is left | How it is put right |
| --- | --- | --- |
| A paste or a molten metal set | A hard lump, carried like a solid | It is softened or melted again where it was made |
| A powder was spilled or dropped | A pile on the floor | It is swept back into a Sack |
| A condition faded | The plain material | It gets the condition again |
| Bound smoke thinned out | Nothing | Not at all: smoke is free |
| Blasting Powder burst | Nothing | A new unit is made |
| An ember died | Nothing | A new one is taken from a fire that burns |
| A frozen block thawed | Its liquid, in a Phial where a player carried it; nothing if it lay on the floor | The liquid is frozen again |

What spills a powder: [M_Inventory_Player › Materials in the Backpack](M_Inventory_Player.md#materials-in-the-backpack).

### A Burst

Blasting Powder is the one material that bursts.

- It bursts when it is spilled or dropped.
- It bursts when something beside it sets it off, as a lit fire does.
- A burst throws back players and loose units around it, and it hurts nobody.

## Tunable Parameters

Values: [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks) and [Inventory › Mishaps](../../06_Balancing/Inventory.md#mishaps)

| Parameter | Meaning |
| --- | --- |
| Fade time | How long Hot, Cold and Charged last once the material leaves its source; a frozen block thaws on the clock of Cold |
| Set time | How long a paste stays soft in a Pot and a metal molten in a Ladle |
| Smoke life | How long bound smoke lasts in its Jar |
| Ember life | How long an ember lasts in an Ember Pot |
| Sweeping up | How long it takes to sweep a pile back into a Sack |
| Burst | How far bursting Blasting Powder throws things |

## Feedback

A condition shows on the material itself: a glow for Hot, frost for Cold, sparks for Charged.

A material that is about to set, fade or thaw shows it before it happens: a paste skins over, a Ladle dims, bound smoke thins. Blasting Powder that is about to burst shows it.

## Dependencies

- [M_Item](M_Item.md): the unit a condition lies on, its material state and its material container.
- [M_Inventory](M_Inventory.md): the inventories a clock runs in, and the ones that hold it up.

## Used By

- [M_Inventory_Player](M_Inventory_Player.md): every clock runs in the backpack, and a carrier can spill a powder.
- [M_Material_Processing](../Processing/M_Material_Processing.md): the stations that lay each condition and take it in their recipes; the fires that Blasting Powder must not stand beside.
- [M_Material_Storage](../Processing/M_Material_Storage.md): the clocks a store holds up.
- [M_Research](../Progression/M_Research.md): when the team gets each condition.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the modifiers made from a material with a condition.
- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

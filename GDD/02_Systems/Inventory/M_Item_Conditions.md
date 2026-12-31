---
id: M_Item_Conditions
type: mechanic
system: Inventory
status: Draft
---

# Item Conditions (Material Conditions, Clocks and Mishaps)

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [Items › Material Conditions](../../../Technical_Design/Inventory/Items.md#material-conditions), [Clocks](../../../Technical_Design/Inventory/Items.md#clocks), [Mishaps](../../../Technical_Design/Inventory/Items.md#mishaps), [Stacks](../../../Technical_Design/Inventory/Items.md#stacks); who starts and ends a clock: [_Inventory_Module › Clocks](../../../Technical_Design/Inventory/_Inventory_Module.md#clocks); a pile and a burst: [The Scene Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#the-scene-inventory)

## Summary

A unit of a material can carry conditions on top of its state ([M_Item › Material States](M_Item.md#material-states)). Some of what a unit is does not last: a condition fades, a paste sets, a frozen block thaws. This doc says what the conditions are, what time does to a unit, and what is left when it goes wrong.

**Contents:** [Material Conditions](#material-conditions) · [Clocks](#clocks) · [Mishaps](#mishaps): [What Leaves Its Place](#what-leaves-its-place), [A Pile](#a-pile), [A Burst](#a-burst)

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

- **In recipes,** which name the conditions of what goes in ([M_Material_Processing › Recipes](../Processing/M_Material_Processing.md#recipes)).
- **In the names of materials.** Most materials with a condition that the technology tree uses have a name and a row of their own: a Glowing Ingot is an Iron Ingot that is Hot, a Charged Shard is a Shard that is Charged ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). Where one has none, the recipe says it, as in "Cast Steel made Hot".

### One Fading Condition

A material has at most one of the three conditions that fade: Hot, Cold or Charged. What lays one of them refuses a material that already has one, so no condition is lost by mistake. Sealed goes with any of them.

## Clocks

A clock is the time a unit has left before it fades, sets, thins out or dies. It is why a material cannot wait anywhere for long, and why the way from where it is made to where it is needed has to be short.

### One Clock per Material

A material has one clock, and it runs out in one of four ways. No material has two of them at once, so a player watches one thing per item.

- A material that is Hot, Cold or Charged loses that condition. A frozen block is Cold, so it thaws on this clock ([M_Item › A Frozen Liquid](M_Item.md#a-frozen-liquid)).
- A paste and a molten metal set.
- Bound smoke thins out.
- An ember dies.

A material that bursts is the one exception. It has no clock until something sets it off; the short one it gets then ends in a burst, and nothing is left of the unit. The list marks the material that bursts ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)).

### When the Clock Runs

The clock starts when the material leaves the place that made it so: for as long as it lies there, nothing runs. A Glowing Ingot stays Hot where it was heated; it starts to cool when a player takes it, goes on cooling in the backpack and loose in the scene, and is a plain Iron Ingot when its time is up. From then on it runs in every inventory, a backpack, the floor and the input of a station among them, with two exceptions:

- **An inventory that holds it up.** The owner of the inventory says which clock it holds up ([M_Inventory › What Its Owner Adds](M_Inventory.md#what-its-owner-adds)); for a storage: [M_Material_Storage › Clocks in a Storage](M_Material_Storage.md#clocks-in-a-storage); for the output of a station: [M_Material_Processing › Product](../Processing/M_Material_Processing.md#product). A clock that was held up starts anew, at full length, when the material is taken out.
- **Anything Sealed.**

A material that is being made into something has no clock any more: a job uses its units up as it begins ([M_Material_Processing › A Job](../Processing/M_Material_Processing.md#a-job)).

### The Clock of a Stack

A stack has one clock, whatever number of units it holds ([M_Item › Stacks](M_Item.md#stacks)).

- **Units that join a stack share their time.** The time the stack has left becomes the average of the two sides, weighted by the number of units of each. A fresh unit gains a large stack that is nearly spent only a little; many fresh units make a nearly spent one almost fresh.
- **Only the units that join are averaged.**
- **What is taken from a stack has the stack's time left.**
- **When the clock ends, every unit of the stack changes together.** A stack of a paste sets to a stack of lumps, a stack that fades is a stack of the plain material, and of a stack that thins out, dies or bursts nothing is left.
- **Units that are set off and units that are not are not equal,** so they never lie in one stack ([A Burst](#a-burst)).

## Mishaps

A mishap costs time, not rare things. Only what the workshop can always make again is truly lost.

| What happened | What is left | How it is put right |
| --- | --- | --- |
| A powder was dropped | A pile on the floor | It is swept back into its Sacks |
| A paste or a molten metal set | A hard lump, carried like a solid | It is softened or melted again where it was made |
| A condition faded | The plain material | It gets the condition again |
| Bound smoke thinned out | Nothing | Not at all: smoke is free |
| Blasting Powder burst | Nothing | A new unit is made |
| An ember died | Nothing | A new one is taken from a fire that burns |
| A frozen block thawed | Its liquid, in a Phial, where a player carried it; nothing on the floor and in an inventory that takes no liquid, such as a Rack | The liquid is frozen again; what ran away is made anew |

### What Leaves Its Place

When a clock ends, a unit can be something that the inventory it lies in does not take. Then it does not stay there.

- **What sets or fades slides off** and lies on the floor beside the thing that held it: an ingot that has cooled on the Rune Anvil, a metal that has set at the Casting Bed.
- **What thaws runs away,** because nothing holds the liquid.

### A Pile

A powder that lies loose is a pile: it is out of its Sack. A stack that is dropped is one pile of so many units.

- **A pile is swept up with a hold,** which takes as many of its units as the backpack has room for. No press takes a single unit out of a pile.
- **A pile is the same powder still:** its units are in their Sacks again the moment they are in a backpack.

### A Burst

Blasting Powder is the one material that bursts.

- **It bursts when it is dropped.** It never lies loose: what was dropped is gone at once.
- **It bursts beside a fire,** in a station or a storage, after a few seconds ([M_Station_Building › Blasting Powder Beside a Fire](../Building/M_Station_Building.md#blasting-powder-beside-a-fire)).
- **A stack that bursts is one burst,** whatever number of units it holds.
- **A burst throws back the loose units around it,** and it hurts nobody. A stack that is thrown joins no other, and one that would come down where there is no ground stays where it lies.

## Tunable Parameters

Values: [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks) and [Inventory › Mishaps](../../06_Balancing/Inventory.md#mishaps)

| Parameter | Meaning |
| --- | --- |
| Fade time | How long Hot, Cold and Charged last once the material leaves its source; a frozen block thaws on the clock of Cold |
| Set time | How long a paste stays soft in a Pot and a metal molten in a Ladle |
| Smoke life | How long bound smoke lasts in its Jar |
| Ember life | How long an ember lasts in an Ember Pot |
| Sweeping up | How long it takes to sweep a pile back into its Sacks |
| Burst | How far a burst reaches, and how far it throws what lies there |

## Feedback

A condition shows on the material itself: a glow for Hot, frost for Cold, sparks for Charged.

A material that is about to set, fade or thaw shows it before it happens: a paste skins over, a Ladle dims, bound smoke thins. Blasting Powder that is about to burst shows it.

## Dependencies

- [M_Item](M_Item.md): the unit a condition lies on, its material state and its material container.
- [M_Inventory](M_Inventory.md): the inventories a clock runs in, and the ones that hold it up.

## Used By

- [M_Inventory_Player](M_Inventory_Player.md): every clock runs in the backpack, and a dropped powder is a pile.
- [M_Material_Storage](M_Material_Storage.md): which clock a storage holds up.
- [M_Material_Processing](../Processing/M_Material_Processing.md): the stands that lay a condition, the recipes that ask for one, and the clocks at a station.

## Waits for Later Steps

What the design of conditions, clocks and mishaps holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **A burst that throws players back:** with the first step that lets something push a character ([_Movement_System](../Movement/_Movement_System.md)).
- **What else asks for a condition:** when the team gets each condition with Research; the modifiers that are made from a material with a condition, each with its station ([M_Weapon_Modifiers › Waits](../Crafting/M_Weapon_Modifiers.md#waits-for-later-steps)).
- **How a condition and a clock that is about to run out look:** with the art.

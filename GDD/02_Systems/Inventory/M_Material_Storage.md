---
id: M_Material_Storage
type: mechanic
system: Inventory
status: Draft
---

# Material Storage (Stores)

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Interaction_Module › Stores](../../../Technical_Design/Interaction/_Interaction_Module.md#stores)

## Summary

A store is a place in the workshop where materials wait until somebody needs them. A player fills it from the backpack and takes units or whole stacks out of it. There are five stores, one for each way a material is kept.

**Contents:** [Stores](#stores) · [What a Store Holds](#what-a-store-holds) · [Filling and Taking](#filling-and-taking)

## Stores

A store does no work: it only keeps what is put into it. It belongs to the whole team, so it is also how players hand materials to one another.

### Why Stores Matter

- **A store evens the work out.** One player brings more than the next step needs, another takes it when it is needed, and neither has to wait for the other.
- **A store frees the backpack.** What a trip brings home does not have to be carried until it is used.
- **A store shows what the team has:** what lies in it can be seen from outside.

### The Five Stores

| Store | Takes | Keeps to one material |
| --- | --- | --- |
| Raw Shelf | Raws | No |
| Rack | Solids, raws and lumps among them; also filled Jars | Yes |
| Lidded Pot | Pastes | Yes |
| Bin | Powders | Yes |
| Tank | Liquids and essences | Yes |

- **What a unit is now decides,** not what it was: a lump of a paste goes into a Rack and not into a Lidded Pot, and so does a frozen liquid.
- **Nothing stores a molten metal.** It goes straight into its next job, or it sets.
- **An ember and loose smoke have no store,** and neither has anything that is no material: a weapon, a component, a helper, a letter, a catalyst.

## What a Store Holds

A store has one inventory, the storage ([M_Inventory › Inventories](M_Inventory.md#inventories)). Its slot count is the size of the store, and its item filter takes what the table above names.

### Keeping to One Material

Four of the five stores keep to their first material ([M_Inventory › Item Filter](M_Inventory.md#item-filter)). So a player who reaches for a Rack of Iron Ingots always gets an Iron Ingot, and never what somebody else has put there. Glowing Ingots go into that Rack too, as a stack of their own.

**The Raw Shelf mixes:** every stack on it may be another raw, so everything a trip has brought can be unloaded there at once.

### Clocks in a Store

A store is no way out of the clocks, except for a paste ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)).

- **A paste does not set in a Lidded Pot,** which holds its clock up ([M_Item_Conditions › When the Clock Runs](M_Item_Conditions.md#when-the-clock-runs)).
- **Every other clock goes on in every store:** what is Hot, Cold or Charged fades, and bound smoke thins out in its Jar.
- **A frozen block that thaws in a Rack is lost.** A Rack holds no liquid, so it runs away as it does on the floor ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

## Filling and Taking

A store has all three inputs ([M_Targeting › The Three Inputs](../Interaction/M_Targeting.md#the-three-inputs)). Being filled is its job, so that is what the hold does.

- **A press takes from the first stack** ([M_Targeting › A Press](../Interaction/M_Targeting.md#a-press)).
- **A hold fills the store** ([M_Targeting › A Hold](../Interaction/M_Targeting.md#a-hold)). An empty store that keeps to one material takes the first one in the backpack that it accepts, and leaves the others.
- **The options button takes a stack:** the whole first stack. If the backpack has not room for all of it, as many units as fit go in, and the rest stays.
- **Others can take from a store** while one player fills it.
- **A full store says so,** to a player who has something that it would take.

## Tunable Parameters

Values: [Inventory › Storage](../../06_Balancing/Inventory.md#storage)

| Parameter | Meaning |
| --- | --- |
| Slot count of each store | How many stacks a Raw Shelf, Rack, Lidded Pot, Bin and Tank hold |
| Filling a store | How long the hold takes |

## Feedback

What lies in a store is seen from outside: one unit of each stack, at the place of its slot.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Inventory](M_Inventory.md): the rules the storage follows.
- [M_Item](M_Item.md): the states and the containers that decide which store takes a material.
- [M_Item_Conditions](M_Item_Conditions.md): the clocks a store does or does not hold up.
- [M_Targeting](../Interaction/M_Targeting.md): the three inputs a store is used with.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)
- [M_Material_Processing](../Processing/M_Material_Processing.md): where a material waits between two stations; the leftover tray is taken from as a store is.

## Waits for Later Steps

What the design of stores holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). Until stores are built by the team, one of each stands in the workshop.

- **Building a store, moving it and taking it down:** with Building. A store stands on the grid like a station and costs nothing, and one that is moved keeps its units.
- **Where stores come from:** with Research. A store needs no research of its own: the first station that makes a state brings what stores it.
- **Pixies, nixies, wisps and streams,** and the perches they sit on: with Transport. A store then evens out two lines, and many lines can start at one. A line that starts at a Raw Shelf takes from it the raws that its target takes, whatever lies there first.
- **Choosing what to take:** a window that shows the store beside the backpack, where a player picks any stack of it. It is meant for the Raw Shelf, where different raws lie side by side. Not designed yet.
- **The shelves of the hall,** which hold every raw the team has, and what is paid from them: with Building.
- **Saving what a store holds:** with the step that brings saving back.

## Open Questions

- A store that is taken down while it holds units: do they drop to the floor, or is it refused until the store is empty?

---
id: M_Material_Storage
type: mechanic
system: Inventory
status: Draft
---

# Material Storage

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Interaction_Module › Storages](../../../Technical_Design/Interaction/_Interaction_Module.md#storages)

## Summary

A storage is a place in the workshop where materials wait until somebody needs them. A player fills it from the backpack, and takes a unit out of it with a press or any stack in its window. There are five storages, one for each way a material is kept.

**Contents:** [Storages](#storages) · [What a Storage Holds](#what-a-storage-holds) · [Filling and Taking](#filling-and-taking) · [The Window](#the-window)

## Storages

A storage does no work: it only keeps what is put into it. It belongs to the whole team, so it is also how players hand materials to one another.

### Why Storages Matter

- **A storage evens the work out.** One player brings more than the next step needs, another takes it when it is needed, and neither has to wait for the other.
- **A storage frees the backpack.** What a trip brings home does not have to be carried until it is used.
- **A storage shows what the team has:** what lies in it can be seen from outside.

### The Five Storages

| Storage | Takes | Keeps to one material |
| --- | --- | --- |
| Raw Shelf | Raws | No |
| Rack | Solids, raws and lumps among them; also filled Jars | Yes |
| Lidded Pot | Pastes | Yes |
| Bin | Powders | Yes |
| Tank | Liquids and essences | Yes |

- **What a unit is now decides,** not what it was: a lump of a paste goes into a Rack and not into a Lidded Pot, and so does a frozen liquid.
- **Nothing stores a molten metal.** It goes straight into its next job, or it sets.
- **An ember and loose smoke have no storage,** and neither has anything that is no material: a weapon, a component, a helper, a letter, a catalyst.

## What a Storage Holds

A storage has one inventory ([M_Inventory › Inventories](M_Inventory.md#inventories)). Its slot count is the size of the storage, and its item filter takes what the table above names.

### Keeping to One Material

Four of the five storages keep to their first material ([M_Inventory › Item Filter](M_Inventory.md#item-filter)). So a player who reaches for a Rack of Iron Ingots always gets an Iron Ingot, and never what somebody else has put there. Glowing Ingots go into that Rack too, as a stack of their own.

**The Raw Shelf mixes:** every stack on it may be another raw, so everything a trip has brought can be unloaded there at once.

### Clocks in a Storage

A storage is no way out of the clocks, except for a paste ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)).

- **A paste does not set in a Lidded Pot,** which holds its clock up ([M_Item_Conditions › When the Clock Runs](M_Item_Conditions.md#when-the-clock-runs)).
- **Every other clock goes on in every storage:** what is Hot, Cold or Charged fades, and bound smoke thins out in its Jar.
- **A frozen block that thaws in a Rack is lost.** A Rack holds no liquid, so it runs away as it does on the floor ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

## Filling and Taking

A storage has all three inputs ([M_Targeting › The Three Inputs](../Interaction/M_Targeting.md#the-three-inputs)). Being filled is its job, so that is what the hold does.

- **A press takes from the first stack** ([M_Targeting › A Press](../Interaction/M_Targeting.md#a-press)).
- **A hold fills the storage** ([M_Targeting › A Hold](../Interaction/M_Targeting.md#a-hold)). An empty storage that keeps to one material takes the first one in the backpack that it accepts, and leaves the others.
- **The options button opens the window** ([The Window](#the-window)).
- **Others can take from a storage** while one player fills it.
- **A full storage says so,** to a player who has something that it would take.

## The Window

A press reaches only the first stack. In the window a player sees every slot of the storage beside the backpack, and picks the stack that moves ([UI_Storage](../../05_UI/Screens/UI_Storage.md)).

- **It works both ways.** A stack of the storage goes into the backpack, a stack of the backpack into the storage. It is the only way to give one chosen stack: a hold gives everything.
- **Whole stacks or single units,** as the player chooses. What does not fit stays, as in every move ([M_Inventory › When a Move Happens](M_Inventory.md#when-a-move-happens)).
- **The same rules as outside it.** What the storage does not take, it does not take here either ([Keeping to One Material](#keeping-to-one-material)), and a clock starts or stands still as for any unit that comes or goes.
- **Every storage has it,** the ones that keep to one material too, so a player learns it once. The leftover tray of a station has none ([M_Material_Processing › Leftovers](../Processing/M_Material_Processing.md#leftovers)).
- **Several players can have it open** at one storage and see what the others do.
- **A player moves only what they saw.** If other units have come into the slot meanwhile, nothing moves.

## Tunable Parameters

Values: [Inventory › Storage](../../06_Balancing/Inventory.md#storage)

| Parameter | Meaning |
| --- | --- |
| Slot count of each storage | How many stacks a Raw Shelf, Rack, Lidded Pot, Bin and Tank hold |
| Filling a storage | How long the hold takes |

## Feedback

What lies in a storage is seen from outside: one unit of each stack, at the place of its slot.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Storage](../../05_UI/Screens/UI_Storage.md)

## Dependencies

- [M_Inventory](M_Inventory.md): the rules its inventory follows.
- [M_Item](M_Item.md): the states and the containers that decide which storage takes a material.
- [M_Item_Conditions](M_Item_Conditions.md): the clocks a storage does or does not hold up.
- [M_Targeting](../Interaction/M_Targeting.md): the three inputs a storage is used with.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md)
- [M_Material_Processing](../Processing/M_Material_Processing.md): where a material waits between two stations; a press takes from the leftover tray as from a storage.

## Waits for Later Steps

What the design of storages holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). Until storages are built by the team, one of each stands in the workshop.

- **Building a storage, moving it and taking it down:** with Building. A storage stands on the grid like a station and costs nothing, and one that is moved keeps its units.
- **Where storages come from:** with Research. A storage needs no research of its own: the first station that makes a state brings what stores it.
- **Pixies, nixies, wisps and streams,** and the perches they sit on: with Transport. A storage then evens out two lines, and many lines can start at one. A line that starts at a Raw Shelf takes from it the raws that its target takes, whatever lies there first.
- **The shelves of the hall,** which hold every raw the team has, and what is paid from them: with Building.
- **Saving what a storage holds:** with the step that brings saving back.

## Open Questions

- A storage that is taken down while it holds units: do they drop to the floor, or is it refused until the storage is empty?

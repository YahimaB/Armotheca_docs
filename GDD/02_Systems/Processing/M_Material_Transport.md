---
id: M_Material_Transport
type: mechanic
system: Processing
status: Draft
---

# Material Transport (Pixies and Nixies)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Automation_Module](../../../Technical_Design/Automation/_Automation_Module.md)

## Summary

How a material gets from one station to the next without a player: a pixie sends what is Shaped through the air as wisps, and a nixie sends what is Shapeless as a stream. Where a material waits in between: [M_Material_Storage](M_Material_Storage.md). How a player carries a material: [M_Inventory_Player](../Inventory/M_Inventory_Player.md).

**Contents:** [Basics](#basics) · [The Transport Inventory](#the-transport-inventory) · [Lines](#lines) · [Pixies](#pixies) · [Nixies](#nixies)

## Basics

Two helpers carry for the team. Each stays where it sits and sends what it carries through the air.

### The Two Movers

Which helper moves a material depends on whether it is Shaped or Shapeless ([M_Item › Material States](../Inventory/M_Item.md#material-states)). Each sends along one straight line, from the output it sits on to one target.

| Mover | Moves | How |
| --- | --- | --- |
| A [pixie](#pixies) | What is Shaped: a solid, or a paste, a powder or bound smoke in its container | Wisps that carry one thing each |
| A [nixie](#nixies) | What is Shapeless: molten metal, a liquid, an essence | A stream |

Loose smoke and fire are moved by neither ([M_Item › Material States](../Inventory/M_Item.md#material-states)).

## The Transport Inventory

A unit on its way along a line is in a transport inventory: the **pixie inventory** of a pixie or the **nixie inventory** of a nixie ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)). Each has one group with one slot, the cargo slot.

| | Pixie inventory | Nixie inventory |
| --- | --- | --- |
| The unit in the cargo slot | The unit in a [wisp](#wisps) | The unit that is pouring in the [stream](#the-stream) |
| Item filter | What is Shaped ([What a Pixie Carries](#what-a-pixie-carries)) | What is Shapeless ([What a Nixie Carries](#what-a-nixie-carries)) |
| Clock | Runs on in the air | Does not run while the unit pours |

- **Who puts in and takes out:** the pixie or nixie alone. It takes the unit from the output it sits on and gives it to its target. Nobody takes the unit out on the way.
- **When the line stops, or the pixie or nixie is taken off:** a unit that is already on its way still arrives, or it is put down on the floor beside the target ([Edge Cases](#edge-cases)).

## Lines

A line is the straight way from the output a pixie or a nixie sits on to its one target. A pixie's wisps fly along it, and a nixie's stream runs along it. Where lines can go is what makes the layout of a floor matter. This section is about the line itself; what is sent along it is in [Pixies](#pixies) and [Nixies](#nixies).

### Where a Line Can Go

- **Straight.** A line never bends around anything, so a player sees at a glance where it can go.
- **Inside one room.** A line stays in the Workshop Hall or in one void room. Between rooms a material goes in a player's backpack, from a realm also through the Aether Chute, and into a void room also through its supply hatch ([M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting)).
- **Within reach.** A line is no longer than the reach of the pixie or nixie at its start. A higher tier reaches farther.

### Flight Heights

A line lies at one of three heights, set by the tier of the pixie or nixie at its start.

| Tier | Height | What blocks the line |
| --- | --- | --- |
| 1 | Low | Every station and store that stands in it |
| 2 | Middle | The tall stations and stores; it passes over the low ones |
| 3 | High | Nothing |

No station or store counts as tall yet, so for now nothing blocks Tier 2 ([Open Questions](#open-questions)).

Players block nothing. A player walks through a low line, and so does a loose item on the floor.

### Crossing

- Lines of one height never cross.
- Lines may meet at their ends: several lines start at one output, and several end at one input.
- A higher line crosses a lower one freely.

### Laying a Line

- A player lays a line by showing the pixie or nixie its target, and takes the line away by showing the same target again.
- A line is checked when it is laid. One that is too long, blocked, or would cross another line of its height cannot be laid, and the player sees why.

### A Line That Stops

A line goes only when a player takes it away or its target is taken down; its pixie or nixie then stays on its output. When a station is built or moved so that a line becomes too long, blocked or crossing, the line stops and shows it, and goes on by itself as soon as it is allowed again. Of two lines that came to cross, the one that was changed last stops.

## Pixies

A pixie is the helper for what is Shaped. It sits on an output and sends each unit that lies there to one target, as a wisp.

### What a Pixie Carries

A pixie carries anything Shaped, one unit at a time:

- a solid, an essence core among them;
- a paste in its Pot;
- a powder in its Sack, which it never spills;
- bound smoke in its Jar.

It carries nothing Shapeless: no molten metal, no liquid and no essence. It carries no ember either.

### Making and Merging

- A pixie is made at the Spirit Stand from one Turned Shaft, which becomes the rod it holds on to ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)).
- Pixies of the same tier are merged into one pixie of the next tier, at the Spirit Stand. Merging is not undone.
- Some pixies are not made: void rooms bring some ([Progression › Void Rooms](../../06_Balancing/Progression.md#void-rooms)), a finished batch contract brings one, and the [Void Merchant](../Progression/M_Void_Merchant.md) sells one now and then. These are of Tier 1.

### Tiers

A pixie has one of three tiers, written 1 to 3. A higher tier sends wisps more often, reaches farther and flies higher ([Lines](#lines)).

### Placing a Pixie

- A pixie is an item. A player carries it in the backpack, like a solid, and sets it onto a perch of an output: the product of a station, its leftover tray, a Rack, a Bin, a Lidded Pot or a Raw Shelf.
- The player then shows the pixie its target: a station that takes what the output gives, or a store. That lays its one [line](#lines).
- While it sits there it is part of the station or the store, not a unit in an inventory ([M_Material_Processing › Hands and Helpers](M_Material_Processing.md#hands-and-helpers)).
- A pixie is taken off again by a player, goes into the backpack and keeps its tier.

### Wisps

- A pixie sends each unit with a wisp. Whenever a unit lies on the output and the target has room, the pixie makes a wisp. The wisp takes the unit, rises to the height of the line, flies along it, puts the unit into the target and is gone.
- A wisp carries one unit, the one in the cargo slot of the [pixie inventory](#the-transport-inventory). Its clock runs on in the air.
- A wisp reserves its place as it starts, so none arrives at a full target. Until there is room, the unit waits on the output.
- Transfer speed is the time between two wisps. It depends on the tier of the pixie alone, not on the length of the line, and several wisps of one line may be in the air at once.
- A unit that can set or fade is never sent to wait. The wisp takes it only when the target takes it straight away ([M_Material_Processing › Units That Can Set or Fade](M_Material_Processing.md#units-that-can-set-or-fade)).

### Sharing an Output

- A pixie takes one perch of the output it sits on. How many perches an output has is a matter of the station ([M_Material_Processing › Perches](M_Material_Processing.md#perches)) or of the store ([M_Material_Storage › Taking From a Store](M_Material_Storage.md#taking-from-a-store)).
- Pixies that share an output take turns, unit by unit. A pixie whose target is full is passed over.

## Nixies

A nixie is the helper for what is Shapeless. It sits on an output and sends what lies there to one target, as a stream.

### What a Nixie Carries

A nixie carries anything Shapeless:

- molten metal;
- a liquid;
- an essence.

It carries nothing Shaped. A liquid that was frozen is a solid ([M_Item › A Frozen Liquid](../Inventory/M_Item.md#a-frozen-liquid)), so a pixie carries the block, not a nixie. A nixie takes the next material clean: nothing of the last one stays behind.

### Making and Merging

- A nixie is made at the Spirit Stand from one pixie and one unit of anything Shapeless ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). It has the tier of that pixie.
- The first nixie can be made as soon as the team has something Shapeless.
- Nixies of the same tier are merged into one nixie of the next tier, at the Spirit Stand. Merging is not undone.
- A nixie and a pixie never merge.

### Tiers

A nixie has one of three tiers, written 1 to 3. A higher tier lets more through its stream, reaches farther and sends its stream higher ([Lines](#lines)).

### Placing a Nixie

- A nixie is an item. A player carries it in the backpack, like a solid, and sets it onto a perch: on the output of a station that gives something Shapeless, or on a Tank.
- The player then shows the nixie its target: a station that takes what the output gives, or a Tank. That lays its one [line](#lines).
- While it sits there it is part of the station or the store, not a unit in an inventory ([M_Material_Processing › Hands and Helpers](M_Material_Processing.md#hands-and-helpers)).
- A nixie is taken off again by a player, goes into the backpack and keeps its tier.

### The Stream

- A nixie sends no wisps. It draws what lies on its output into a stream that rises to the height of the line, runs along it and pours into the target. The material flows bare, without a Ladle or a Phial.
- **A stream pours without a pause.** For as long as the output has something to give and the target has room, one unit follows the other without a gap, and the target fills evenly. Then the stream stops, and it runs again by itself.
- A stream is still counted in units, and it holds one at a time: the one that is pouring, in the cargo slot of the [nixie inventory](#the-transport-inventory). A unit has arrived when all of it has poured in; until then the target shows how much of it has come. The stream begins a unit only when the target has room for it, and holds that room until the unit is in, so nothing pours into a full target.
- Transfer speed is how many units the stream lets through in a minute. It depends on the tier of the nixie alone, not on the length of the line.
- Nothing sets or fades in a stream: the clock of a unit does not run while it pours.
- A unit that can set or fade, as molten metal can, is never sent to wait. The stream takes it only when the target takes it straight away ([M_Material_Processing › Units That Can Set or Fade](M_Material_Processing.md#units-that-can-set-or-fade)).

### Sharing an Output

- A nixie takes one perch of the output it sits on. How many perches an output has is a matter of the station ([M_Material_Processing › Perches](M_Material_Processing.md#perches)) or of the store ([M_Material_Storage › Taking From a Store](M_Material_Storage.md#taking-from-a-store)).
- Nixies that share an output take turns, unit by unit. A nixie whose target is full is passed over.

## Player Input

A pixie or a nixie is set from the backpack onto a perch with a press of interact, as an item is put into a station. Its line is laid by pressing interact at the pixie or nixie and then at the target. It is taken off with the options button at the pixie or nixie, and goes back into the backpack ([M_Targeting › Options](../Interaction/M_Targeting.md#options)).

## Tunable Parameters

Values: [Processing › Transport](../../06_Balancing/Processing.md#transport). How many pixies a void room brings: [Progression › Void Rooms](../../06_Balancing/Progression.md#void-rooms).

| Parameter | Meaning |
| --- | --- |
| Transfer speed | How many units a minute a pixie of each tier sends as wisps, and a nixie of each tier lets through its stream |
| Reach | How long a line of each tier may be |
| Flight speed | How fast a wisp flies and a stream runs along its line |
| Merging | How many of one tier make one of the next |

## Edge Cases

- A wisp that is in the air finishes its flight, also when its line stops or its pixie is taken off meanwhile. If its target is gone or does not take the unit any more, for example because the unit set or faded on the way, it puts the unit down beside the place it flew to ([M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)), and the line goes on with the next one.
- A stream that is cut off, because its line stops or its nixie is taken off, still delivers the unit it had begun. If its target is gone or does not take the unit any more, the unit is left beside the place it ran to, in its vessel ([M_Item › Vessels](../Inventory/M_Item.md#vessels), [M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)).
- Two players lay lines that would cross at the same moment: the first one stands, the second is refused.
- What drops when a station is taken down, and when one can be lifted: [M_Station_Building › Moving and Taking Down](M_Station_Building.md#moving-and-taking-down).

## Feedback

A line is seen as a faint thread in the air, from the pixie or nixie to its target, at the height it runs. A wisp carries what it holds in plain sight, and a stream has the colour and glow of what flows in it. A line that has stopped turns to the colour for "danger", and the unit it could not send waits on its output. A player who lays a line sees how far it can reach and, where the line is refused, what stands in its way or which line it would cross. The three tiers of a pixie look different from each other, and so do the three tiers of a nixie.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): set a pixie or a nixie, show its target.
- The preview of a line while it is laid has no doc yet ([_UI_Flow › Designed Without a Doc](../../05_UI/_UI_Flow.md#designed-without-a-doc)).

## Dependencies

- [M_Item](../Inventory/M_Item.md): the material states, Shaped and Shapeless, and their material containers.
- [M_Item_Conditions](../Inventory/M_Item_Conditions.md): the clocks, and what goes wrong with a material.
- [M_Inventory](../Inventory/M_Inventory.md): the rules a transport inventory follows, and the scene inventory that takes a unit that could not arrive.
- [M_Material_Processing](M_Material_Processing.md): the stations a material travels between, their input slots and the perches of their outputs.
- [M_Material_Storage](M_Material_Storage.md): the stores a line starts or ends at.
- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack that a pixie or a nixie is carried in, the ways between rooms, and the vessel of each state.
- [M_Station_Building](M_Station_Building.md): the grid that lines lie on.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Which stations and stores are tall? It is decided with the review of the stations.
- A pixie inventory has one cargo slot, but several wisps of one line may be in the air at once, each with a unit. Does every wisp bring a cargo slot of its own, or does a pixie send the next wisp only when the last one has arrived? The second would make a long line slower.
- A long line is as fast as a short one, so reach, flight height and crossing are all that make the layout matter. Play decides whether that is enough.
- The Channel, which poured molten metal into the station next door, is set aside for now: a nixie carries molten metal. Whether molten metal gets a mover of its own again is open.

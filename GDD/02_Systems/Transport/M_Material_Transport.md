---
id: M_Material_Transport
type: mechanic
system: Transport
status: Draft
---

# Material Transport (Pixies and Nixies)

> **System:** [_Transport_System](_Transport_System.md) · **Technical:** [_Transport_Module › Lines](../../../Technical_Design/Transport/_Transport_Module.md#lines), [Sending](../../../Technical_Design/Transport/_Transport_Module.md#sending)

## Summary

How a unit gets from one station or storage to the next without a player. A pixie sends what is Shaped through the air as wisps, and a nixie sends what is Shapeless as a stream. Each stays where it sits and has one straight line to one target. What the helpers are and how they are set: [M_Helpers](M_Helpers.md).

**Contents:** [Perches](#perches) · [Lines](#lines) · [What Is Sent, and When](#what-is-sent-and-when) · [Pixies](#pixies) · [Nixies](#nixies)

## Perches

A perch is a place where one pixie or nixie sits. It belongs to an output, and the helper there sends what lies on that output.

| Output | What is sent from it |
| --- | --- |
| The product of a station | The product ([M_Material_Processing › Product](../Processing/M_Material_Processing.md#product)) |
| The leftover tray of a station | The leftover ([M_Material_Processing › Leftovers](../Processing/M_Material_Processing.md#leftovers)) |
| A storage | The first stack that the target takes, whatever lies before it ([M_Material_Storage](../Inventory/M_Material_Storage.md)) |

- **The number of perches** limits how many lines start at an output. Players take from it as before.
- **Helpers that share an output take turns,** unit by unit: the one that has waited longest comes first. One whose target takes nothing now is passed over.

## Lines

A line is the straight way from the station or storage a helper sits on to its one target, from the middle of one to the middle of the other. Where lines can go is what makes the layout of a floor matter.

### Where a Line Can Go

- **To a station or a storage** that can take something the output can give and the helper carries. Not to the thing it starts at, and not to the assembly bench.
- **Within reach.** A higher tier reaches farther.
- **Straight.** A line never bends around anything, so a player sees at a glance where it can go.
- **Inside one room.**

### Flight Heights

A line lies at one of three heights, set by the tier of its helper.

| Tier | Height | What blocks the line |
| --- | --- | --- |
| 1 | Low | Everything that stands in its way, the assembly bench too |
| 2 | Middle | What is tall: the Cinder Kiln, the Emberheart Forge and the Mingling Crucible |
| 3 | High | Nothing |

What a line starts and ends at does not block it. Neither does a player, who walks through a low line, nor a loose item.

### Crossing

- **Lines of one height never cross.**
- **They may meet at their ends:** several lines start at one station or storage, and several end at one.
- **Lines of different heights cross freely.**

### Laying a Line

- **A player takes up the line** of a helper in the [helpers mode](M_Helpers.md#the-helpers-mode), walks to its target and lays it there. Until then nothing has changed, and a line that the helper had goes on.
- **A line that is not allowed cannot be laid,** and the player sees why: too long, something in the way, it would cross another line, or the target takes nothing that could come.
- **Choosing the same target again takes the line away.**

### A Line That Stops

A line goes only when a player takes it away, when its helper is taken off or when its target is taken down; in the last case the helper stays and waits for a new one. When something is built or moved so that a line becomes too long, blocked or crossing, it stops and shows it. It goes on by itself as soon as it is allowed again. Of two lines that came to cross, the one that was changed last stops: that is the one that was laid or whose ends were moved.

## What Is Sent, and When

- **One unit at a time.** A helper has one cargo slot, an inventory of its own ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)). What is on its way lies there, and nobody takes it out.
- **Only when the target has room.** The place is kept from other lines from the moment the unit leaves. Until there is room, the unit waits on the output.
- **Only what the target takes as it is set now.** A line never sets a station to another work.
- **A hearth is fed like the input.** Where Charcoal is also an ingredient, a unit goes where fewer lie, as one from a player does ([M_Material_Processing › Feeding a Hearth](../Processing/M_Material_Processing.md#feeding-a-hearth)).
- **What fades or sets is never sent to wait** ([M_Item_Conditions › Clocks](../Inventory/M_Item_Conditions.md#clocks)). It goes to a storage only if that holds its clock up, and to a station only if a job begins with it at once and by itself: it is the last unit the job needs, nothing else holds the job up, and the station works alone or has an imp. Until then it waits on the output, where its clock does not run.
- **How fast** depends on the tier alone, not on the length of the line.

## Pixies

### What a Pixie Carries

A pixie carries everything that is Shaped ([M_Item › Shaped](../Inventory/M_Item.md#shaped)), and components:

- a solid, a lump and a frozen liquid among them;
- a paste in its Pot, a powder in its Sack, which it never spills, and bound smoke in its Jar;
- a component, to a Rack or to the station that works modifiers into it.

It carries nothing Shapeless, no ember, no weapon and no helper.

### Wisps

- **A pixie sends each unit with a wisp.** The wisp takes the unit, rises to the height of the line, flies along it, puts the unit into the target and is gone.
- **The next wisp starts** when the time between two wisps is over and the last one has arrived.
- **The clock of a unit runs in the air.**

## Nixies

### What a Nixie Carries

A nixie carries everything that is Shapeless ([M_Item › Shapeless](../Inventory/M_Item.md#shapeless)): a liquid, an essence, a molten metal. It carries nothing Shaped, and no frozen liquid, which is a block. It takes the next material clean: nothing of the last one stays behind.

### The Stream

- **A nixie draws what lies on its output into a stream** that rises to the height of the line, runs along it and pours into the target. The material flows bare, without a Ladle or a Phial.
- **A stream pours without a pause.** For as long as there is something to send and the target has room, one unit follows the other without a gap. Then the stream stops, and it runs again by itself.
- **It is still counted in units.** A unit has arrived when all of it has poured in.
- **What sets has to wait for its job** all the same ([What Is Sent, and When](#what-is-sent-and-when)): Molten Steel pours into a Casting Bed one unit for each job.
- **Nothing sets or fades in a stream:** the clock of a unit does not run while it pours.

## Tunable Parameters

Values: [Transport › Helpers](../../06_Balancing/Transport.md#helpers), [Lines](../../06_Balancing/Transport.md#lines); what is tall: [Building › Price and Size](../../06_Balancing/Building.md#price-and-size)

| Parameter | Meaning |
| --- | --- |
| Perches | How many helpers sit on each output |
| Units a minute | How many wisps a pixie of each tier sends, and how many units a nixie of each tier lets through |
| Reach | How long a line of each tier may be |
| Flight speed | How fast a wisp flies |
| Tall | Which stations a line of Tier 2 cannot pass |

## Edge Cases

- **A line stops, or its helper is taken off, while a unit is on its way:** the unit still arrives.
- **The target is gone, or does not take the unit any more:** it lands on the floor beside the place it was sent to ([M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)). That happens when the unit set or faded on the way, when a player set the station to another work, or when a player was faster and filled the place.
- **What a helper sits on is taken down:** the unit that is on its way falls to the floor there.
- **Two players lay lines that would cross at the same moment:** the first one stands, and the other is refused.

## Feedback

- **A line is a faint thread in the air,** at the height it runs, from the helper to its target. Everybody sees it, always.
- **A wisp carries what it holds in plain sight,** and a stream has the colour of what flows in it.
- **A line that has stopped** has the colour for danger.
- **While a player lays a line** they see the thread before it is laid, in the colour of whether it is allowed, and how far it can reach.

## UI

- [UI_Lines](../../05_UI/World/UI_Lines.md): the threads, what flies along them, and the line that is being laid.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): why a line cannot be laid.

## Dependencies

- [M_Helpers](M_Helpers.md): the pixies and nixies, their tiers, and how they are set.
- [M_Item](../Inventory/M_Item.md): what is Shaped and what is Shapeless.
- [M_Item_Conditions](../Inventory/M_Item_Conditions.md): the clocks that decide when a unit may leave.
- [M_Inventory](../Inventory/M_Inventory.md): the filters and the room of every target, and the scene inventory that takes a unit that could not arrive.
- [M_Material_Processing](../Processing/M_Material_Processing.md), [M_Material_Storage](../Inventory/M_Material_Storage.md): where lines start and end.
- [M_Station_Building](../Building/M_Station_Building.md): the floor the lines lie over.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

What the design of transport holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Lines in a void room,** which stay in their room: with Exploration.
- **Saving the lines:** with the step that brings saving back.
- **A target that shows how much of a unit has poured in:** with the art.

## Open Questions

- A long line is as fast as a short one, so reach, height and crossing are all that make the layout matter. Play decides whether that is enough.
- The Channel, which poured molten metal into the station next door, is set aside: a nixie carries it. Whether molten metal gets a mover of its own again is open.

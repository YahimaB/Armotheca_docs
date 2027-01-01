---
id: M_Helpers
type: mechanic
system: Transport
status: Draft
---

# Helpers (Imps, Pixies and Nixies)

> **System:** [_Transport_System](_Transport_System.md) · **Technical:** [_Transport_Module › The Helpers Mode](../../../Technical_Design/Transport/_Transport_Module.md#the-helpers-mode), [Seats and Perches](../../../Technical_Design/Transport/_Transport_Module.md#seats-and-perches)

## Summary

A helper is a small spirit that does the work of a player. The team makes helpers at the Spirit Stand, carries them in the backpack and sets them onto stations and storages, where they work until somebody takes them off.

**Contents:** [The Three Helpers](#the-three-helpers) · [Making and Merging](#making-and-merging) · [Tiers](#tiers) · [The Helpers Mode](#the-helpers-mode) · [Moving and Taking Down](#moving-and-taking-down)

## The Three Helpers

| Helper | What it does | Where it sits |
| --- | --- | --- |
| Imp | Works a station that wants hands ([M_Material_Processing › Imps](../Processing/M_Material_Processing.md#imps)) | On the station, which has one place for it |
| Pixie | Sends what is Shaped along its line ([M_Material_Transport › Pixies](M_Material_Transport.md#pixies)) | On a [perch](M_Material_Transport.md#perches) of a station or a storage |
| Nixie | Sends what is Shapeless along its line ([M_Material_Transport › Nixies](M_Material_Transport.md#nixies)) | On a perch too |

- **A helper is an item** without a clock. It lies in a backpack like any other, and a helper of another tier is another item.
- **Where a helper sits is an inventory of the station or the storage** ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)) with a place for one helper in each slot.

## Making and Merging

The Spirit Stand makes helpers, by hand like everything there. What each is made from: [_Item_List › Helpers](../../03_Entities/Items/_Item_List.md#helpers).

- **An imp** is a spirit bound into a Forged Head.
- **A pixie** holds on to a Turned Shaft, of any timber.
- **A nixie** is a pixie that was given something Shapeless: a liquid, an essence or a molten metal. It has the tier of that pixie.
- **Two equal helpers are merged** into one of the next tier. Merging is not undone, and the highest tier is merged no further.
- **An imp can do this work too,** so a team can have its helpers grow in number by themselves.

## Tiers

A helper has one of three tiers, written 1 to 3. They have nothing to do with the tiers of stations and materials.

| Helper | What a higher tier does better |
| --- | --- |
| Imp | It works faster |
| Pixie, nixie | It sends more often, its line reaches farther and flies higher ([M_Material_Transport › Flight Heights](M_Material_Transport.md#flight-heights)) |

## The Helpers Mode

Helpers are set in a state of its own that a player begins in the building menu, as rearranging is ([M_Station_Building › Rearranging](../Building/M_Station_Building.md#rearranging)). While it lasts, the inputs act on the helpers and lines of what the player stands before, and not on what it does otherwise. So nobody sets a helper by mistake while working, and everything about helpers is in one place.

### Setting a Helper

- **A press sets the first helper of the backpack** that has a free place here. The prompt names it.
- **An imp** goes onto a station that wants hands. The assembly bench has no place for one: joining weapons stays with the players.
- **A pixie or a nixie** goes onto a free perch. It does nothing until it has a line.
- **A pixie or a nixie without a line comes first:** while one sits there, the press takes up its line ([M_Material_Transport › Laying a Line](M_Material_Transport.md#laying-a-line)).
- **The options button has the rest:** setting one onto the leftover tray, giving a helper another target, and taking helpers off.

### Taking a Helper Off

- **It goes into the backpack** of the player who takes it off and keeps its tier. Without room there it stays.
- **Its line goes with it.** What is on its way still arrives ([M_Material_Transport › Edge Cases](M_Material_Transport.md#edge-cases)).
- **A job that an imp has begun stays** in the station, as any work that was let go.

## Moving and Taking Down

- **A station or a storage that is moved** takes its helpers and their lines along ([M_Station_Building › Moving](../Building/M_Station_Building.md#moving)).
- **When it is taken down,** its helpers go into the backpack of the player who does it, and what does not fit falls to the floor ([M_Station_Building › Taking Down](../Building/M_Station_Building.md#taking-down)).

## Player Input

While the helpers mode lasts:

| Input | Action |
| --- | --- |
| Press interact | Take up the line of a helper that has none; otherwise set the first helper of the backpack that has a place here. With a line taken up: lay it to what the player stands before |
| Options button | The list of everything else here. With a line taken up: put it back |
| Building button | End the mode |

## Tunable Parameters

Values: [Transport › Helpers](../../06_Balancing/Transport.md#helpers); how long the Spirit Stand takes: [Processing › Stations](../../06_Balancing/Processing.md#stations); how fast an imp works: [Processing › Imps](../../06_Balancing/Processing.md#imps)

| Parameter | Meaning |
| --- | --- |
| Merging | How many helpers of one tier make one of the next |
| Perches | How many pixies and nixies sit on a station, its leftover tray and a storage |

## Edge Cases

- **Two players set a helper onto the last free place at the same moment:** the first one sits, and the other stays in its backpack.
- **A player leaves the game with helpers in the backpack:** they are items like any other ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)).

## Feedback

- **A helper is seen where it sits,** and its tier can be told.
- **A helper that cannot be set says why:** the backpack has none for this place, or every place is taken.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): where the mode begins.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Options](../../05_UI/Screens/UI_Options.md): what the inputs do meanwhile.
- [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md): how it ends.

## Dependencies

- [M_Material_Processing](../Processing/M_Material_Processing.md): the Spirit Stand, and the stations an imp works.
- [M_Material_Storage](../Inventory/M_Material_Storage.md): the storages with their perches.
- [M_Station_Building](../Building/M_Station_Building.md): what the helpers sit on.
- [M_Targeting](../Interaction/M_Targeting.md): the three inputs, which the mode gives another meaning.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
- [M_Material_Transport](M_Material_Transport.md): the pixies and nixies that send.

## Waits for Later Steps

What the design of helpers holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Helpers that are not made:** pixies that come with a void room or a finished contract, with Exploration and Orders; one the Void Merchant sells, with Endgame and market.
- **Saving which helper sits where:** with the step that brings saving back.

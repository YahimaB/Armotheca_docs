---
id: M_Station_Building
type: mechanic
system: Building
status: Draft
---

# Station Building

> **System:** [_Building_System](_Building_System.md) · **Technical:** [_Building_Module › Building](../../../Technical_Design/Building/_Building_Module.md#building), [The Grid](../../../Technical_Design/Building/_Building_Module.md#the-grid)

## Summary

The team builds stations and storages, as many as it wants, and arranges them on the grid of its workshop floor. What stands can be moved at any time for free, and taken down for its full price.

**Contents:** [Building](#building) · [The Grid](#the-grid) · [Rearranging](#rearranging) · [Neighbours](#neighbours)

## Building

A player chooses a station or a storage in the building menu, sees it in front of them on the grid, turns it and sets it down. It is paid at that moment and stands at once.

### What Can Be Built

- **Every station that is researched** ([M_Research](../Progression/M_Research.md#what-a-research-unlocks)), and the storages that came with them ([M_Material_Storage › Where They Come From](../Inventory/M_Material_Storage.md#where-they-come-from)).
- **The same one again,** as often as the team wants. A second Rune Anvil is the answer to a bottleneck.
- **Not the assembly bench, the mailbox, the lectern or the merchant's stall.** The workshop has one of each, and they stand where they are.

### What Building Costs

- **A station costs raws.** The stations that stand at the start cost nothing else, however many the team builds of them, so a team can never lose the means to begin again.
- **Every other station costs gold too.** That is what the first letters are for.
- **Storages cost nothing.**

### Where It Is Taken From

- **The raws are taken from the backpack** of the player who builds, and what is missing there from the storages of the workshop.
- **The gold is the team's** ([M_Currencies](../Progression/M_Currencies.md)).
- **All or nothing:** where a part of the price is missing, nothing is taken and nothing is built.

### The Start

The stations for a first sword stand on the floor from the start, with a Raw Shelf: the Cinder Kiln, the Emberheart Forge, the Ember Stand, the Rune Anvil and the Carving Spindle. They are moved and taken down like any other. On the shelf lie the raws for a few swords ([Progression › The Start](../../06_Balancing/Progression.md#the-start)).

Beside the floor stand the mailbox, the lectern with the racks of the Armoury and the merchant's stall.

## The Grid

The building floor is a grid of square cells. A station or a storage covers a few of them, and larger stations cover more. The grid decides where something fits, and what stands beside what.

### Where a Place Is Allowed

A place is allowed only if all of this is true:

- **Every cell it would cover is on the floor and free.** The ring around the assembly bench and the lanes that lead to it are kept free.
- **The cell in front of it is free,** where a player stands to use it, and it covers no such cell of anything else.
- **No player stands there.**
- **It cuts nothing off:** everything that stands and every player can still be reached.
- **The player stands close to it.**

What lies loose on the cells is no obstacle: it is pushed out in front.

## Rearranging

Rearranging is a state of its own that a player begins in the building menu. While it lasts the player acts on the stations and storages themselves, and not on what they do, so nobody moves a station by mistake while working.

### Moving

- **Moving is free,** and as often as wanted.
- **It stays where it is until it is set down.** The player walks around with a preview only. Meanwhile everybody can use the station, and its job goes on.
- **Everything goes with it:** what lies in it and on its leftover tray, its fire, the work it is set to, a job that has begun, and the helpers that sit on it with their lines ([M_Material_Transport › A Line That Stops](../Transport/M_Material_Transport.md#a-line-that-stops)).
- **A player who is working at it** is left behind, and the hold ends as it does when a player walks away ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)).

### Taking Down

- **Taking down gives the full price back:** the raws into the backpack of the player who does it, and what does not fit there onto the floor; the gold to the team.
- **Helpers go into the backpack too,** whether they sit on it or lie in it. What does not fit falls to the floor.
- **Everything else that lay in it falls to the floor** where it stood, and meets what anything does that is dropped: a powder is a pile, and Blasting Powder bursts ([M_Item_Conditions › Mishaps](../Inventory/M_Item_Conditions.md#mishaps)).
- **A job that has begun is lost,** with the units it has used up. So is the Charcoal that burns in a hearth.
- **It takes a moment,** so it does not happen by a wrong press.

## Neighbours

Neighbours are stations and storages whose cells share an edge. What stands beside each other can matter.

### Blasting Powder Beside a Fire

One material must not lie beside a fire: Blasting Powder.

- **Blasting Powder in a station or a storage bursts when a neighbour's fire is lit.** It does not happen at once: it holds out for a few seconds.
- **It is saved** when the powder is taken away, when one of the two is moved away or taken down, or when the fire goes out in time. The next time it holds out as long again.
- **Which fires count:** every fire that burns ([M_Material_Processing › Fires](../Processing/M_Material_Processing.md#fires)). So the Emberheart Forge is always a danger, a Cinder Kiln only while it works.
- **Only what lies in a station or a storage is in danger.** A player who carries powder past a fire is safe.
- **What a burst does:** [M_Item_Conditions › A Burst](../Inventory/M_Item_Conditions.md#a-burst). All the powder in that slot is gone; the station or the storage and everything else in it stay as they are.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `B` | D-pad up | Open the building menu; while placing or rearranging: end it |
| Interact | Interact | Set down; while rearranging: move what the player stands before |
| `R` | Right shoulder | Turn it by a quarter |
| Options button | Options button | Put back: nothing is built or moved. While rearranging, held: take down what the player stands before |

- **After something new is set down,** the player is back in the game.
- **After something is moved or put back,** the player goes on rearranging, until they end it.
- The keys can be changed ([UI_Controls](../../05_UI/Screens/UI_Controls.md)).

## Tunable Parameters

Values: [Building › Price and Size](../../06_Balancing/Building.md#price-and-size), [The Floor](../../06_Balancing/Building.md#the-floor), [Handling](../../06_Balancing/Building.md#handling)

| Parameter | Meaning |
| --- | --- |
| Raws, Gold | What a station costs |
| Size | How many cells a station or a storage covers |
| Cell, Floor | How long one side of a cell is, and how many cells the floor has |
| Kept free | How wide the ring around the assembly bench and the lanes are |
| Taking down | How long the hold takes |
| Powder beside a fire | How long it holds out |

## Edge Cases

- **Somebody else uses up the last raws or the gold while a player looks for a place:** the prompt says that the price is missing, and nothing is built. The menu says what.
- **Two players choose the same place:** the first one builds, and the other pays nothing and is told why.
- **Two players move the same station:** it goes where the last one sets it down. If one takes it down, the other's preview ends.
- **A player leaves the game while placing or moving:** nothing has happened yet, so nothing has to be put back.
- **A letter asks for something whose station has been taken down:** it stays on the board ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md#only-what-the-team-can-make)).

## Feedback

- **The player sees beforehand** whether a place is allowed, and reads the reason if it is not.
- **Everybody is told** when powder beside a fire begins to give way ([UI_Messages](../../05_UI/Hud/UI_Messages.md)).

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): choosing, and the price.
- [UI_Placement_Preview](../../05_UI/World/UI_Placement_Preview.md): the grid, and where it would stand.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): what the inputs do meanwhile, and why a place is not allowed.
- [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md): the keys that belong to building.

## Dependencies

- [M_Material_Processing](../Processing/M_Material_Processing.md): the stations, and what a job and a fire are.
- [M_Material_Storage](../Inventory/M_Material_Storage.md): the storages, and what lies in them.
- [M_Inventory](../Inventory/M_Inventory.md): the scene inventory that takes what falls to the floor.
- [M_Currencies](../Progression/M_Currencies.md): the gold.
- [M_Research](../Progression/M_Research.md): what can be built.
- [M_Targeting](../Interaction/M_Targeting.md): the three inputs, which rearranging gives another meaning.
- [M_Item_Conditions](../Inventory/M_Item_Conditions.md): what a burst is.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)
- [M_Commission_Criteria](../Orders/M_Commission_Criteria.md): letters ask only for what the stations that stand can make.
- [M_Helpers](../Transport/M_Helpers.md), [M_Material_Transport](../Transport/M_Material_Transport.md): helpers sit on what stands, and lines run over the floor.

## Waits for Later Steps

What the design of building holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Void rooms,** each with a building floor of its own: with Exploration.
- **The two colours of the preview by the colour vision setting:** with that setting.
- **A Smoke Snare that catches the Smoke of its neighbour:** with the Smoke Snare.

## Open Questions

- Play decides whether Blasting Powder beside a fire is a puzzle or a nuisance.

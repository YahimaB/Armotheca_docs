---
id: M_Targeting
type: mechanic
system: Interaction
status: Draft
---

# Targeting & Prompts

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Targeting](../../../Technical_Design/Interaction/_Interaction_Module.md#targeting), [The Three Inputs](../../../Technical_Design/Interaction/_Interaction_Module.md#the-three-inputs), [Moving Units](../../../Technical_Design/Interaction/_Interaction_Module.md#moving-units)

## Summary

The game picks one best target in front of the player and names the action before it happens. Every target is used with the same three inputs, and each input means one thing.

**Contents:** [The Target](#the-target) · [The Three Inputs](#the-three-inputs) · [A Press](#a-press) · [A Hold](#a-hold) · [Press or Hold](#press-or-hold) · [Options](#options)

## The Target

The target is the one object an input would reach right now. A player always sees which one it is, so nothing happens to an object they did not mean.

- **One target at a time.** The best target is chosen within a short reach, favouring the object the player faces over one that is merely closer.
- **Only this target gets a prompt.** It names the object and what a press, a hold and the options button would do ([UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)).
- **The state of the target changes the verb.** A closed gate shows `Open`, an open one `Close`.
- **What the backpack holds changes it too.** Something that takes items shows `Give Iron Ingot` to a player with an Iron Ingot in the backpack, and `Take Iron Ingot` once it holds one.
- **An action that cannot be done now shows a short reason** instead of failing silently. Where two reasons hold, the one about the player's own backpack is shown.
- **While a player places or rearranges,** the inputs act on that and not on the targets of the workshop ([M_Station_Building](../Building/M_Station_Building.md#player-input)).
- **Only a player on the ground has a target.** What each movement state allows: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions).

## The Three Inputs

A player never has to guess what a button does: the input says which kind of thing happens, at every target. The backpack decides which item moves, never which kind of thing happens.

| Input | What it does | Examples | Rules |
| --- | --- | --- | --- |
| Press interact | Moves one unit between the target and the backpack. At a target that holds no items it is the target's one use. Done at once | Take a loose unit, give a unit; open a gate, read a board | [A Press](#a-press), [M_Instant_Interaction](M_Instant_Interaction.md) |
| Hold interact | The target's own job, the thing it is there for; it takes time | Turn a crank, take a whole loose stack, fill a storage, work a station; later, harvest a node | [A Hold](#a-hold), [M_Continuous_Interaction](M_Continuous_Interaction.md) |
| Options button | Everything else the target can do | Lock a gate, look into a storage, choose what a station makes | [Options](#options) |

A target does not have to offer all three.

## A Press

A press moves one unit, and it takes before it gives. A player learns it once and uses it at everything that holds items.

- **It takes** when the target has something to take and the backpack has room for it.
- **Otherwise it gives** one unit of the first stack in the backpack that the target accepts and has room for ([M_Inventory_Player › Taking and Putting](../Inventory/M_Inventory_Player.md#taking-and-putting)).
- **One press never does both,** and the prompt names which of the two it will be, and the item.
- **What a target offers to take** is told with the target.

## A Hold

A hold does the one job the target is there for, and that job does not change with what the backpack holds.

- **A hold never gives or takes a single unit.** Where the target's job is to be filled, as with a storage ([M_Material_Storage](../Inventory/M_Material_Storage.md#filling-and-taking)), a hold gives as many units as there is room for. A loose stack is there to be taken, so a hold takes as many of its units as the backpack has room for; a loose stack of one unit has only the press.
- **A target without a job of its own has no hold.**

## Press or Hold

A press and a hold share one button, so the game has to tell them apart without making either feel slow.

- **A target that offers only one of the two** gets it the moment the button goes down.
- **A target that offers both** waits for the tap time: a button released within it was a press, a button still down after it starts the hold.

## Options

An option is anything a target can do that is neither its one use nor its own job.

- **Options have their own button,** so they never compete with a press or a hold.
- **An option is offered only when it can be done:** a gate offers `Lock` only while it is closed. So an option never needs a reason why it cannot be done.
- **A press of the button does the option,** and the prompt names it.
- **An option that takes time is held** on the options button, and runs as a hold of interact does ([M_Continuous_Interaction](M_Continuous_Interaction.md)).

Which option a target has is told with the target.

### Several Options

- **A target with several options** opens a list of them at the press of the button. It is the same list at every target ([UI_Options](../../05_UI/Screens/UI_Options.md)).
- **The first row is what is wanted most often,** and pressing the button twice does it.
- **An option that takes time is never one of several:** it is the only option of its target.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `E` | West button | Press: move one unit, or the target's one use. Hold: the target's own job |
| `F` | North button | The option of the target, or the list of them; held for an option that takes time |

Both can be changed ([UI_Controls](../../05_UI/Screens/UI_Controls.md)).

## Tunable Parameters

Values: [Interaction › Targeting](../../06_Balancing/Interaction.md#targeting)

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Options](../../05_UI/Screens/UI_Options.md)

## Dependencies

- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack a press takes into and gives from.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md); every feature with interactions.
- [M_Material_Processing](../Processing/M_Material_Processing.md): the inputs at a station.

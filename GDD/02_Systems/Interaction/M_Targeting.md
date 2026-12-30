---
id: M_Targeting
type: mechanic
system: Interaction
status: Draft
---

# Targeting & Prompts

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Targeting](../../../Technical_Design/Interaction/_Interaction_Module.md#targeting)

## Summary

The game picks one best target in front of the player and names the action before it happens. Every target is used with the same three inputs, and each input means one thing.

**Contents:** [The Target](#the-target) · [The Three Inputs](#the-three-inputs) · [Press or Hold](#press-or-hold) · [Options](#options)

## The Target

The target is the one object an input would reach right now. A player always sees which one it is, so nothing happens to an object they did not mean.

- **One target at a time.** The best target is chosen within a short reach, favouring the object the player faces over one that is merely closer.
- **Only this target gets a prompt.** It names the object and what a press, a hold and the options button would do ([UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)).
- **The state of the target changes the verb.** A closed gate shows `Open`, an open one `Close`.
- **An action that cannot be done now shows a short reason** instead of failing silently.
- **Only a player on the ground has a target.** What each movement state allows: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions).

## The Three Inputs

A player never has to guess what a button does: the input says which kind of thing happens, at every target.

| Input | What it does | Examples | Rules |
| --- | --- | --- | --- |
| Press interact | The target's one use, done at once | Open a gate, read a board | [M_Instant_Interaction](M_Instant_Interaction.md) |
| Hold interact | The target's own job, the thing it is there for; it takes time | Turn a crank; later, work a station or harvest a node | [M_Continuous_Interaction](M_Continuous_Interaction.md) |
| Options button | Everything else the target can do | Lock a gate; later, choose what a station makes | [Options](#options) |

A target does not have to offer all three: one without a job of its own has no hold.

## Press or Hold

A press and a hold share one button, so the game has to tell them apart without making either feel slow.

- **A target that offers only one of the two** gets it the moment the button goes down.
- **A target that offers both** waits for the tap time: a button released within it was a press, a button still down after it starts the hold.

## Options

An option is anything a target can do that is neither its one use nor its own job.

- **Options have their own button,** so they never compete with a press or a hold.
- **An option is offered only when it can be done:** a gate offers `Lock` only while it is closed. So an option never needs a reason why it cannot be done.
- **A press of the button does the option.**
- **An option that takes time is held** on the options button, and runs as a hold of interact does ([M_Continuous_Interaction](M_Continuous_Interaction.md)).

Which option a target has is told with the target.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `E` | West button | Press: the target's one use. Hold: the target's own job |
| `F` | North button | The option of the target; held for an option that takes time |

Both can be changed ([UI_Controls](../../05_UI/Screens/UI_Controls.md)).

## Tunable Parameters

Values: [Interaction › Targeting](../../06_Balancing/Interaction.md#targeting)

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md); every feature with interactions.

## Waits for Later Steps

- **A press that moves one item** between the target and the backpack, taking before it gives, and a verb that depends on what the backpack holds: with Inventory.
- **A hold that fills a target** from the backpack: with Inventory.
- **Several options at one target.** On `master` the options button then opens a short list at the prompt. How a player chooses in it, and how an option that takes time is done from it, is not designed. It returns with the first target that has several options, which is a station; until then a target has one.

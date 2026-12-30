---
id: _Interaction_Module
type: module
module: Interaction
namespace: Armotheca.Interaction
status: Draft
---

# Interaction Module

> **Design:** [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Targeting](#targeting) · [The Three Inputs](#the-three-inputs) · [Holds](#holds) · [Moving Units](#moving-units) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Adding a Target](#adding-a-target) · [Test Targets](#test-targets) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) | [Architecture](#architecture--implementation-approaches) |
| [M_Targeting](../../GDD/02_Systems/Interaction/M_Targeting.md) | [Targeting](#targeting): the target and its prompt; [The Three Inputs](#the-three-inputs); the press that takes and gives and the hold that moves many: [Moving Units](#moving-units) |
| [M_Instant_Interaction](../../GDD/02_Systems/Interaction/M_Instant_Interaction.md) | [The Three Inputs](#the-three-inputs): `IInstantInteractable`, and the local option; [Moving Units](#moving-units): `UnitOptions` |
| [M_Continuous_Interaction](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md) | [Holds](#holds): `IContinuousInteractable`, `HoldProgress`; the holds that move units: [Moving Units](#moving-units) |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | `InteractionPrompt` here; the view in [_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt) |

---

## Technical Specifications

- **Targeting rate:** the local player's target is looked for ten times a second, and once more in the frame a button goes down. Not during a hold.
- **Candidates:** colliders on the layer `Interactable` inside a ball in front of the player's chest. Its farthest point ahead is the reach of the balancing sheet, and it reaches a fifth of that behind. A target's component and its collider are on one object.
- **Options per target:** at most `InteractionOption.MaxPerTarget`, written into a buffer the caller owns.
- **Host check:** an intent is carried out only within the reach plus `HostReachTolerance`, which allows for latency.
- **Allocations:** none in the scan, in the building of the prompt and in the reading of the buttons. `OnPromptChanged` is raised only when the prompt differs from the last one.
- **Dependencies:** `Armotheca.Interaction` references Core, Movement and Inventory.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Contracts with options, and shared building blocks

**Key statements**
- A target is anything that implements `IInteractable`: it has a name and writes the options it offers a player right now.
- An option (`InteractionOption`) says which of the three inputs reaches it, its verb, whether it is blocked and why, whether it is local, and whether it is held.
- Options are made only by four factories, `Press`, `Hold`, `Option` and `HeldOption`, so a combination the design does not have cannot be written: an option of the options button is never blocked, and a local option is never held.
- `IInstantInteractable` carries out an option at once. `IContinuousInteractable` begins and ends one that is held, and shows its progress.
- The acting player is a player ID. A target that moves units asks for that player's inventory by it ([Moving Units](#moving-units)).
- Every character has two components. `PlayerInteractor` is the local player's side: it tells what the inputs would do and turns the chosen option into an intent. `InteractionExecutor` is the host's side: it checks an intent and has the target carry it out.
- `PlayerInteractor` creates two plain classes when its character becomes the local player's. `TargetTracker` finds the target and builds the prompt. `InteractionButtons` reads the two buttons and says which option they choose.
- The rules are plain C# in `Domain/` and are tested without a scene: `TargetChoice` scores a candidate, `PromptRules` picks what each input reaches, `UnitOptions` writes what a target offers that moves units, `TapOrHold` tells a tap from a hold, `HoldProgress` counts a hold.

**Key decisions**
- A player must never have to guess what a button does, so the trigger of an option says which kind of thing happens.
- The prompt on a client and the check on the host read the same list of options, from replicated state only, so they cannot disagree about what a target offers.
- Option IDs travel in intents and are stable per kind of target.
- Blocked reasons are codes and verbs are text keys; the interface turns both into words.
- Targets are tested without a player prefab, because they get an ID and not a component.

### Rejected

- **Approach A — Interface contracts and a central interactor:** a target can offer only one press and one hold, and what several holds share is rewritten in every target.
- **Approach B — Data-driven interaction table:** it cannot express logic of one target, and the actions still need code.

---

## Targeting

**Key statements**
- `InteractionScanner` asks the physics for the colliders in the ball without allocating, leaves out every target that offers this player nothing, and keeps the one with the lowest score.
- The score is `TargetChoice.Score`: the distance to the collider's surface, plus the facing weight times the share of a half turn between the way the player faces and the direction to the collider's middle. Both are measured on the ground.
- `TargetTracker` scans, and has no target while the character is airborne or rolling ([_Movement_System › Interactions](../../GDD/02_Systems/Movement/_Movement_System.md#interactions)). The host does not check the movement state: movement is the owner's ([_Movement_Module › Networking](../Movement/_Movement_Module.md#networking)).
- `PromptRules.Build` makes the `InteractionPrompt` from the target's name and options: the first option of each trigger is the one that input reaches. A target writes its options in the order of importance.
- A target that has several options for the options button shows the first. The list waits ([M_Targeting › Waits](../../GDD/02_Systems/Interaction/M_Targeting.md#waits-for-later-steps)).

**Key decisions**
- The prompt is a value that can be compared, so `TargetTracker` can tell a new prompt from the same one found again, and the interface writes its texts only then.

---

## The Three Inputs

`InteractionButtons` reads `Interact` and `Options` of the input context `Gameplay` ([_Core_Module › Input](../Core/_Core_Module.md#input)) and decides between a press and a hold with `TapOrHold`, which the drop button of the backpack uses too. `PlayerInteractor` asks it in `Update`, on the owner only, and sends what was chosen.

| Input | What is sent |
| --- | --- |
| `Interact` goes down, the prompt has a press or a hold | `RequestUse` with that option, at once |
| `Interact` goes down, the prompt has both | Nothing yet, and the target is kept. Released within `TapSeconds`: `RequestUse` with the press. Still down after it: `RequestUse` with the hold. If a screen has taken the button away meanwhile, nothing |
| `Options` goes down | `RequestUse` with the option |
| The button of an option that is held is released | `RequestStopHold` |

One intent serves all three: whether an option is done at once or held is a property of the option, which the host reads itself.

- **A local option is not sent.** `PlayerInteractor` raises `OnLocalOption` with the target and the option's ID, and whoever has an interface for that target opens it. The target has nothing to carry out, so it needs no component on the network.
- **An option that is blocked is not sent.**
- **A button of a map that is off reads released,** so a screen that opens ends a hold without knowing of it.

---

## Holds

**Key statements**
- `HoldProgress` is the count of one hold: the players at it, the progress in seconds of one player's work, and the time since the last player let go. The target that offers the hold owns it and advances it on the host tick.
- Each further player adds `ExtraPlayerSpeedBonus` of one player's speed. `Join` refuses when all places are taken.
- `Advance` returns true each time the duration is reached, and what is over counts for the next round.
- While nobody holds, the progress stays as it is for `ProgressRetentionSeconds` and is then set to zero. The owner ticks until `IsIdle` (nobody holds and nothing is kept), so kept progress is lost even when nobody comes back.
- `InteractionExecutor` owns the running hold of its player: one at a time. On the host tick it ends the hold when the target says the player no longer holds, and when the player is out of reach.
- **The lease.** `InteractionExecutor` is an `IPlayerBound` ([_Core_Module › Leases](../Core/_Core_Module.md#leases)): when its player leaves, it ends the hold, and the target frees the place. A target needs no lease of its own for a hold.
- **Rooted.** Every frame `PlayerInteractor` roots its character ([_Movement_Module › States](../Movement/_Movement_Module.md#states)) exactly while the host says it holds and the button is still down. When the movement state becomes `Rolling` or `Airborne`, it stops the hold.

**Key decisions**
- Progress, players and the kept time are implemented once and used by composition, because every target with a hold needs them.
- Seconds and not ticks: `HoldProgress` gets the time of a tick from its owner and knows no clock.
- What the host says about a hold is a round trip behind the button. So the root follows both, the host's word and the local button, and a player who lets go or rolls is free in the same frame.

---

## Moving Units

Design: [M_Targeting › A Press](../../GDD/02_Systems/Interaction/M_Targeting.md#a-press) and [A Hold](../../GDD/02_Systems/Interaction/M_Targeting.md#a-hold). What a move is and who carries it out: [_Inventory_Module › Moving](../Inventory/_Inventory_Module.md#moving).

**Key statements**
- A target that moves units gets the acting player's inventory from `PlayerInventories` by the player ID: on a client for the prompt, on the host for the move ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)).
- `UnitOptions` holds what a target offers that moves units: `WritePress` and `WriteFill` for one with groups of slots, `WriteLoose` for a loose stack. Each writes options into the target's buffer from slot groups, a stack and whether another player holds the target, so the rule of taking before giving and the reasons stand in one place and are tested without a scene.
- `WritePress` asks the target's offering group for its first filled slot and its accepting group for the first stack of the backpack it has room for ([M_Targeting › A Press](../../GDD/02_Systems/Interaction/M_Targeting.md#a-press)). It writes one press: possible, or blocked with `BackpackFull` where there is something to take and `NothingToGive` where there is not. A target that only offers units and has none gets no press. `UnitPress` carries the chosen one out on the host with `InventoryTransfer`, a service, so it is in `Runtime/`.
- `WriteFill` is the hold that gives as many units as fit; the host carries it out with `InventoryTransfer.MoveAll`.
- The option IDs of taking, giving and filling, and those of a loose stack, are fixed in `UnitOptions`.
- An option says what it is about: `InteractionOption.About(objectKey, count)` adds the name of the item, and for a hold how many units it would take. The prompt shows both ([_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt)).
- `LooseStackTarget` is the target of a loose stack: a component on `PF_LooseStack` beside Inventory's `LooseStack`. A pile takes longer than another stack ([Data](../Inventory/_Inventory_Module.md#data)), and a stack of one unit has no hold, so that the press does not wait for the tap time.
- `AbstractSoloHoldTarget` is the base of a target whose hold is for one player and done once. It replicates the progress and who holds, and runs a `HoldProgress` that it makes when a hold begins, because a target may take another time from one hold to the next. A subclass gives the duration and `Complete`, which is called last, after the hold has ended.
- The object of a loose stack is pooled and goes when its last unit is taken, so whatever takes units comes last in a method.

**Key decisions**
- The stack is Inventory's and its target is Interaction's, because Interaction references Inventory and never the reverse: Inventory knows no targets.
- Taking and giving are two options, so that of two players who press at once the second cannot undo the first.
- The prompt and the host's check ask the same questions of the same replicated slots (`SlotGroup.RoomFor`, `TryFindFirstFor`), so they agree on what a press would move.

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `RequestUse` | Owner → host | The player uses an option | Target, option ID |
| `RequestStopHold` | Owner → host | The button is released, a roll, a screen | — |

- **Authority:** the host. It looks the option up in the target's list again and carries it out only if it is there, available and not local, and if the target is in reach. An option that is held begins the player's hold; any other is done at once.
- **Replicated state:** `InteractionExecutor.IsHolding`, which the host writes, and whatever a target replicates of itself, its progress included. A target's `GetOptions` reads only that, and the replicated slots of the acting player's inventory.
- **Late join:** a joiner gets every target as it is, because a target's state is replicated state.
- **Disconnect:** the lease ends the leaver's hold ([Holds](#holds)).
- **Two players at once:** the host carries out intents in the order they arrive. A target whose use has two outcomes gives each its own option ID. The second of two equal intents then names an option the target no longer offers and is refused, so it cannot undo the first.
- **Bandwidth:** one small message per use, one more when a hold is let go, and a target's progress at most ten times a second.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `InteractionSettings` | `Reach`, `FacingWeight`, `TapSeconds` | [Interaction › Targeting](../../GDD/06_Balancing/Interaction.md#targeting) |
| `InteractionSettings` | `ProgressRetentionSeconds`, `ExtraPlayerSpeedBonus` | [Interaction › Continuous Interaction](../../GDD/06_Balancing/Interaction.md#continuous-interaction) |
| `InteractionSettings` | `HostReachTolerance` | Technical: 1.5 m |

The asset is `Data/Settings/Settings_Interaction`, registered in the session scope by `InteractionSessionInstaller`. The type has no defaults: the asset is the one copy of the sheet, and the tests read it. How long a hold takes and how many players it has room for is a value of its target.

Runtime state: the target and the prompt of the local player, on their machine; the running hold of each player, on the host. None of it is saved.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `PlayerInteractor.OnPromptChanged` | The local player's prompt is another one than before | The interaction prompt ([_UI_Module](../UI/_UI_Module.md#interaction-prompt)) |
| `PlayerInteractor.OnLocalOption` | The local player chose a local option | Whoever opens the interface of that target; today `TestNoteOpener` |

---

## Adding a Target

1. **The component** implements `IInstantInteractable`, `IContinuousInteractable` or both, or `IInteractable` alone when every option of it is local. One that the host changes derives from `AbstractInjectedNetworkBehaviour`.
2. **Its options** are written from replicated state only, most important first, each with an ID of its own per outcome ([Networking](#networking)). The four factories of `InteractionOption` say what can be offered. A target that holds units writes its press and its fill with `UnitOptions` ([Moving Units](#moving-units)).
3. **A hold** composes `HoldProgress` and advances it on the host tick until it is idle ([Holds](#holds)); what the prompt needs of it, such as the progress and how many players hold, is replicated by the target. A hold for one player that is done once derives from `AbstractSoloHoldTarget` instead.
4. **Its collider** is on the same object as the component, on the layer `Interactable`.
5. **Its words:** a name key, verb keys and, for a new reason, a `blocked.<reason>` key in `GameTexts` ([_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt)).
6. **A networked prefab** needs **Generate** on `Settings_NetworkPrefabs` ([_Networking_Module › Setup](../Networking/_Networking_Module.md#setup)).

`TestGate`, `TestCrank` and `TestStore` are the examples.

---

## Test Targets

Four targets of white blocks stand in the `Workshop` scene under `Test_Targets`, so that every part of this module can be tried before the game's own targets return ([Rebuild_Plan › Step 3](../../Development_Phases/Rebuild_Plan.md#step-3-what-was-left-out)). Their code is in `Armotheca.DevTools`, which a release build does not have: before one is made the targets leave the scene, and `UiInstaller` points to `PF_UI_Game` in place of its test variant ([_UI_Module › The Prefabs](../UI/_UI_Module.md#the-prefabs)).

| Target | Offers | Shows |
| --- | --- | --- |
| `Test_Gate` (`TestGate`) | Press: `Open` or `Close`, for everyone. Option: `Lock` while closed, `Unlock` while locked. A locked gate blocks `Open` with `Locked` | An instant use that is replicated, a blocked press, an option that is done at once |
| `Test_Crank` (`TestCrank`) | Hold: `Turn`, for two players at once; each round counts a turn. Held option: `Unwind`, for one player, while it has turns and nobody holds | A hold that repeats, players holding together, `Busy`, kept progress, a held option |
| `Test_Board` (`TestBoard`) | Press: `Read`, local | A local option: the note opens for the reader only. The board is a plain component, not on the network |
| `Test_Store` (`TestStore`) | Press: `Take` what it holds, else `Give` from the backpack. Hold: `Fill`, for one player. It has four slots, takes solids only and holds every clock up, and shows a unit of each stack on its top | A press that takes before it gives, a hold that moves many, a filter that refuses, a clock that stands still |

When each goes: [Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#step-5-what-was-left-out). The loose stacks around the targets are real targets on test content.

---

## Unity C# Reference Code

The contracts of `Assets/_Project/Scripts/Interaction` that other modules implement or read, as they are built.

```csharp
// Interaction/Domain/IInteractable.cs
namespace Armotheca.Interaction
{
    /// <summary>
    /// Anything a player can target. The component sits on the object whose collider, on the layer Interactable, is the place to
    /// reach. An object that only has local options needs no network identity; every other one is a NetworkBehaviour.
    /// </summary>
    public interface IInteractable
    {
        /// <summary>Text key.</summary>
        string NameKey { get; }

        /// <summary>
        /// Writes what is offered to this player, most important first, and returns the count. Reads replicated state only, so the
        /// prompt on a client and the check on the host see the same list. Asked all the time: no allocation.
        /// </summary>
        int GetOptions(ulong playerId, InteractionOption[] buffer);
    }
}
```

```csharp
// Interaction/Domain/IInstantInteractable.cs
namespace Armotheca.Interaction
{
    /// <summary>Does what takes no time: a press, or an option of the options button that is not held.</summary>
    public interface IInstantInteractable : IInteractable
    {
        /// <summary>Host, after the option was checked.</summary>
        void Interact(byte optionId, ulong playerId);
    }
}
```

```csharp
// Interaction/Domain/IContinuousInteractable.cs
namespace Armotheca.Interaction
{
    /// <summary>Does what is held. The object advances its own progress on the host tick, with a HoldProgress.</summary>
    public interface IContinuousInteractable : IInteractable
    {
        /// <summary>Replicated.</summary>
        float Progress01 { get; }

        /// <summary>Host, after the option was checked. False if the player cannot join after all.</summary>
        bool Begin(byte optionId, ulong playerId);

        /// <summary>Host. The player lets go; safe for one who does not hold.</summary>
        void End(ulong playerId);

        /// <summary>Host. False once the object has ended the hold itself, for example because its job is done.</summary>
        bool IsHeldBy(ulong playerId);
    }
}
```

```csharp
// Interaction/Domain/InteractionOption.cs
using System;

namespace Armotheca.Interaction
{
    /// <summary>One thing a target offers a player right now.</summary>
    public readonly struct InteractionOption : IEquatable<InteractionOption>
    {
        /// <summary>The room for options in every buffer that is handed to a target.</summary>
        public const int MaxPerTarget = 8;

        public bool IsAvailable => Blocked == BlockedReason.None;

        public readonly byte Id; // stable per object type; sent in the intent
        public readonly InteractionTrigger Trigger;
        public readonly string VerbKey; // text key: "verb.open"
        public readonly BlockedReason Blocked;

        /// <summary>It opens an interface for the acting player only. The host has no part in it.</summary>
        public readonly bool IsLocal;

        /// <summary>It runs while its button is held: every hold, and an option of the options button that takes time.</summary>
        public readonly bool IsHeld;

        /// <summary>Text key of the item that it moves, or null.</summary>
        public readonly string ObjectKey;

        /// <summary>How many units a hold would take now, or 0 where the number says nothing.</summary>
        public readonly int Count;

        private InteractionOption(
            byte id,
            InteractionTrigger trigger,
            string verbKey,
            BlockedReason blocked,
            bool isLocal,
            bool isHeld,
            string objectKey = null,
            int count = 0
        )
        {
            Id = id;
            Trigger = trigger;
            VerbKey = verbKey;
            Blocked = blocked;
            IsLocal = isLocal;
            IsHeld = isHeld;
            ObjectKey = objectKey;
            Count = count;
        }

        public static InteractionOption Press(byte id, string verbKey, BlockedReason blocked = BlockedReason.None, bool isLocal = false)
        {
            return new InteractionOption(id, InteractionTrigger.Press, verbKey, blocked, isLocal, false);
        }

        public static InteractionOption Hold(byte id, string verbKey, BlockedReason blocked = BlockedReason.None)
        {
            return new InteractionOption(id, InteractionTrigger.Hold, verbKey, blocked, false, true);
        }

        /// <summary>For the options button, done at once. It is offered only while it can be done, so it is never blocked.</summary>
        public static InteractionOption Option(byte id, string verbKey, bool isLocal = false)
        {
            return new InteractionOption(id, InteractionTrigger.Options, verbKey, BlockedReason.None, isLocal, false);
        }

        /// <summary>For the options button, and it takes time.</summary>
        public static InteractionOption HeldOption(byte id, string verbKey)
        {
            return new InteractionOption(id, InteractionTrigger.Options, verbKey, BlockedReason.None, false, true);
        }

        /// <summary>The same option, and which item it moves.</summary>
        public InteractionOption About(string objectKey, int count = 0)
        {
            return new InteractionOption(Id, Trigger, VerbKey, Blocked, IsLocal, IsHeld, objectKey, count);
        }

        public bool Equals(InteractionOption other)
        {
            return Id == other.Id && Trigger == other.Trigger && VerbKey == other.VerbKey && Blocked == other.Blocked && IsLocal == other.IsLocal && IsHeld == other.IsHeld &&
                   ObjectKey == other.ObjectKey && Count == other.Count;
        }

        public override bool Equals(object other)
        {
            return other is InteractionOption option && Equals(option);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(Id, Trigger, VerbKey, Blocked, IsLocal, IsHeld, ObjectKey, Count);
        }
    }
}
```

```csharp
// Interaction/Domain/InteractionTrigger.cs
namespace Armotheca.Interaction
{
    /// <summary>The three inputs. Each means one thing at every target.</summary>
    public enum InteractionTrigger : byte
    {
        Press = 0, // of the interact button: the target's one use, or one unit that is taken or given
        Hold = 1, // of the interact button: the target's own job, or as many units as fit
        Options = 2 // the options button: everything else
    }
}
```

```csharp
// Interaction/Domain/BlockedReason.cs
namespace Armotheca.Interaction
{
    /// <summary>Why a press or a hold cannot be done right now. The interface has a text for each: "blocked." and the name.</summary>
    public enum BlockedReason : byte
    {
        None = 0,
        Busy = 1, // every place at the target is taken
        Locked = 2,
        BackpackFull = 3, // the target has something to take, and the backpack no room for it
        NothingToGive = 4 // no stack in the backpack is accepted here and has room
    }
}
```

```csharp
// Interaction/Domain/InteractionPrompt.cs
using System;

namespace Armotheca.Interaction
{
    /// <summary>What the prompt shows for the current target: its name and what each of the three inputs would do.</summary>
    public readonly struct InteractionPrompt : IEquatable<InteractionPrompt>
    {
        public readonly string TargetNameKey;
        public readonly InteractionOption? Press;
        public readonly InteractionOption? Hold;
        public readonly InteractionOption? Option; // of the options button

        public InteractionPrompt(string targetNameKey, InteractionOption? press, InteractionOption? hold, InteractionOption? option)
        {
            TargetNameKey = targetNameKey;
            Press = press;
            Hold = hold;
            Option = option;
        }

        public bool Equals(InteractionPrompt other)
        {
            return TargetNameKey == other.TargetNameKey && Nullable.Equals(Press, other.Press) && Nullable.Equals(Hold, other.Hold) && Nullable.Equals(Option, other.Option);
        }

        public override bool Equals(object other)
        {
            return other is InteractionPrompt prompt && Equals(prompt);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(TargetNameKey, Press, Hold, Option);
        }
    }
}
```

The other files, with their path from `Assets/_Project/Scripts`; the sections above say what each does:

| File | What it holds |
| --- | --- |
| `Interaction/Domain/HoldProgress.cs` | The players, the progress and the kept time of one hold |
| `Interaction/Domain/PromptRules.cs` | Which of a target's options the three inputs reach |
| `Interaction/Domain/TargetChoice.cs` | The score of a candidate for the target |
| `Interaction/Data/InteractionSettings.cs` | The type of the asset `Settings_Interaction` |
| `Interaction/Runtime/InteractionLayers.cs` | The layer `Interactable` and its mask |
| `Interaction/Runtime/InteractionScanner.cs` | The physics query for the best target in front of a player |
| `Interaction/Runtime/PlayerInteractor.cs` | The local player's side: passes on the target and the prompt, sends the intents, follows a hold, roots the character |
| `Interaction/Runtime/TargetTracker.cs` | The target of the local player and its prompt: when to scan, and whether the prompt is another one |
| `Interaction/Runtime/InteractionButtons.cs` | The two buttons and the names of their actions: which option they choose, and whether a button is pressed or held |
| `Interaction/Runtime/InteractionExecutor.cs` | The host's side: the check of an intent, the running hold, the lease |
| `Interaction/Domain/UnitOptions.cs` | What a target offers that moves units: the press and the fill at slots, the press and the hold at a loose stack |
| `Interaction/Domain/TapOrHold.cs`, `TapDecision.cs` | Whether one button is tapped or held, and the answer |
| `Interaction/Runtime/UnitPress.cs` | Host: carries out the press that `UnitOptions` wrote for a target with slots |
| `Interaction/Runtime/AbstractSoloHoldTarget.cs` | The base of a target whose hold is for one player and done once |
| `Interaction/Runtime/LooseStackTarget.cs` | The target of a loose stack: taking one unit, taking the stack, sweeping up a pile |
| `Interaction/InteractionPlayerInstaller.cs` | Registers in the local player scope: the character's `PlayerInteractor` |
| `Interaction/InteractionSessionInstaller.cs` | Registers in the session scope: `InteractionSettings` |
| `Interaction/Armotheca.Interaction.asmdef` | The assembly of the module; references Core, Movement, Inventory, PurrNet, VContainer and the Input System |

The test content, in `Armotheca.DevTools`:

| File | What it holds |
| --- | --- |
| `DevTools/Targets/TestGate.cs`, `TestCrank.cs`, `TestBoard.cs` | Three of the [test targets](#test-targets) |
| `DevTools/Targets/TestStore.cs`, `TestStoreInventory.cs`, `TestStoreView.cs` | The fourth: the target, its inventory of one group, and the look of what it holds |
| `DevTools/Targets/TestNoteScreen.cs`, `TestNoteOpener.cs` | The board's screen, and the component of `PF_UI_Game_Test` that opens it on `OnLocalOption` |

---

## Testing Notes

- **EditMode (`InteractionTests`):** the values of `Settings_Interaction` are those of the balancing sheet, read from the doc, row for row (`HostReachTolerance` is technical and not in the sheet); of two candidates the closer wins, one the player faces beats a slightly closer one at the side, one behind loses; the prompt takes the first option of each trigger, has nothing for an input the target does not offer, and keeps a blocked option with its reason; the factories make only the combinations the design has.
- **EditMode (`HoldProgressTests`):** a hold fills over its duration, two players are faster by the bonus, a third is refused where two have room, progress is kept within the retention and gone after it, and what is over at completion counts for the next round.
- **EditMode (`UnitOptionsTests`):** a press takes before it gives; it gives the first stack the target accepts; each blocked reason; the fill and its reasons; taking, giving and filling have IDs of their own; at a loose stack a pile has only the sweeping and a single unit only the press, the hold tells how many units it would take, and `Busy` gives way to the reason of the backpack. `InteractionTests` also check that what an option is about counts when two are compared.
- **EditMode (`TapOrHoldTests`):** a button that is let go within the tap time was tapped, one still down after it is held, each is told once, and a cancelled one is neither.
- **EditMode (`ContentTests`):** every test target has its collider on its own object, on the layer `Interactable`. That the installers are listed and everything is registered is checked with the containers ([Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes)).
- **PlayMode (`InteractionTests`):** a host alone, with real key presses. At the gate the prompt shows the press and the option, `E` opens it and the verb changes, a locked gate blocks the press and `E` does nothing. At the board `E` opens the note and `Escape` closes it. In the air and with nothing in reach there is no prompt.
- **PlayMode (`HoldTests`):** a host alone at the crank, with real key presses. A hold makes progress and roots the character, releasing ends it and keeps the progress, a roll ends it and leaves the character free, a screen that opens ends it, a full hold counts a turn, and holding `F` unwinds.
- **PlayMode (`LooseStackTests`, `StoreTests`):** a host alone, with real key presses. A press takes one unit of a loose stack and the prompt names it; a tap takes one unit and a held button the whole stack, at a target that offers both; a pile offers only the sweeping; a full backpack blocks with its reason; a stack that was taken whole, dropped and taken again is a pooled object used twice. At the store a press gives into it and the next takes back, and a hold fills it with what it accepts and leaves the rest.
- **PlayMode, second process (`TwoPlayerTests`):** the test client joins with `-bot gate` and the host sees the gate open; with `-bot hold` the host sees the guest at the crank and rooted, and when the client's process is killed, the place at the crank is free and the member list has shrunk.
- **Not tested:** `Busy` at a loose stack or the store in a running game, which needs a second player who holds; two players pressing at the same moment; a hold that ends because the player is pushed out of reach, since nothing pushes; latency.

---

## Waits for Later Steps

What `Scripts/Interaction` holds on `master` and does not hold here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The targets that hold items:** sockets, trays, racks and stores, each with its system. The first are the stores of Storage.
- **A reason for a target that is full:** with the first target that can be full and offers nothing to take.
- **Further blocked reasons:** each with the target that gives it.
- **Presses judged by timing, gauges and holds that play themselves:** with Processing and its mini-games.
- **A target that goes before all others:** with the first action that one finishes.
- **A hold that confirms something and starts over when let go:** with its first user.
- **The list of the characters in a session:** with the first system that asks for a teammate's character.
- **A check of the line of sight on the host:** `master` named it and did not build it. Decide with the first wall a target can stand behind.

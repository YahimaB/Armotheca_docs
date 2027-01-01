---
id: _Interaction_Module
type: module
module: Interaction
namespace: Armotheca.Interaction
status: Draft
---

# Interaction Module

> **Design:** [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Targeting](#targeting) · [The Three Inputs](#the-three-inputs) · [Holds](#holds) · [Struck Holds](#struck-holds) · [Moving Units](#moving-units) · [Storages](#storages) · [Handing Over](#handing-over) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Adding a Target](#adding-a-target) · [Test Targets](#test-targets) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) | [Architecture](#architecture--implementation-approaches) |
| [M_Targeting](../../GDD/02_Systems/Interaction/M_Targeting.md) | [Targeting](#targeting): the target and its prompt; [The Three Inputs](#the-three-inputs); the press that takes and gives and the hold that moves many: [Moving Units](#moving-units) |
| [M_Instant_Interaction](../../GDD/02_Systems/Interaction/M_Instant_Interaction.md) | [The Three Inputs](#the-three-inputs): `IInstantInteractable`, and the local option; [Moving Units](#moving-units): `UnitOptions` |
| [M_Continuous_Interaction](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md) | [Holds](#holds): `IContinuousInteractable`, `NetworkHold`; the holds that move units: [Moving Units](#moving-units) |
| [M_Material_Storage](../../GDD/02_Systems/Inventory/M_Material_Storage.md) | [Storages](#storages) |
| [UI_Storage](../../GDD/05_UI/Screens/UI_Storage.md) | The moves in [Storages](#storages); the view in [_UI_Module › Storage](../UI/_UI_Module.md#storage) |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | `InteractionPrompt` here; the view in [_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt) |

---

## Technical Specifications

- **Targeting rate:** the local player's target is looked for ten times a second, and once more in the frame a button goes down. Not during a hold.
- **Candidates:** colliders on the layer `Interactable` inside a ball in front of the player's chest. Its farthest point ahead is the reach of the balancing sheet, and it reaches a fifth of that behind. A target's component and its collider are on one object.
- **Options per target:** at most `InteractionOption.MaxPerTarget`, written into a buffer the caller owns.
- **Host check:** an intent is carried out only within the reach plus `HostReachTolerance`, which allows for latency.
- **Allocations:** none in the scan, in the building of the prompt and in the reading of the buttons. `OnPromptChanged` is raised only when the prompt or the list of options differs from the last one.
- **Dependencies:** `Armotheca.Interaction` references Core, Movement and Inventory.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Contracts with options, and shared building blocks

**Key statements**
- A target is anything that implements `IInteractable`: it has a name and writes the options it offers a player right now.
- An option (`InteractionOption`) says which of the three inputs reaches it, its verb, whether it is blocked and why, whether it is local, and whether it is held.
- Options are made only by four factories, `Press`, `Hold`, `Option` and `HeldOption`, so a combination the design does not have cannot be written: an option of the options button is never blocked, and a local option is never held.
- `IInstantInteractable` carries out an option at once. `IContinuousInteractable` says how one that is held is held and what a full bar does; the hold itself is a `NetworkHold`, which the target declares as a field.
- The acting player is a player ID. A target that moves units asks for that player's inventory by it ([Moving Units](#moving-units)).
- A player's interactions have two sides. `PlayerInteractor` is the local player's: it tells what the inputs would do and turns the chosen option into an intent. It is a service of the local player's container, so it exists for the own character only. `InteractionExecutor` is the host's side, a component on every character: it checks an intent and has the target carry it out.
- `PlayerInteractor` uses two plain classes. `TargetFinder` finds the target and builds the prompt. `InteractionButtons` reads the two buttons and says which option they choose.
- The rules are plain C# and are tested without a scene: in `Domain/` `InteractionPrompt.Of` picks what each input reaches and `TapOrHold` tells a tap from a hold; in `Runtime/` `UnitOptions` writes what a target offers that moves units, and moves them.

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
- `TargetFinder` asks the physics for the colliders in the ball without allocating, leaves out every target that offers this player nothing, and keeps the one with the lowest score.
- The score is `TargetFinder.Score`: the distance to the collider's surface, plus the facing weight times the share of a half turn between the way the player faces and the direction to the collider's middle. Both are measured on the ground.
- There is no target while the character is airborne or rolling ([_Movement_System › Interactions](../../GDD/02_Systems/Movement/_Movement_System.md#interactions)). The host does not check the movement state: movement is the owner's ([_Movement_Module › Networking](../Movement/_Movement_Module.md#networking)).
- `InteractionPrompt.Of` makes the prompt from the target's name and options: the first option of each trigger is the one that input reaches. A target writes its options in the order of importance.
- Of several options for the options button the prompt holds the first. That there are more is told by the list of options ([The Three Inputs](#the-three-inputs)).

**Key decisions**
- The prompt is a value that can be compared, so `TargetFinder` can tell a new prompt from the same one found again, and the interface writes its texts only then.

---

## The Three Inputs

`InteractionButtons` reads `Interact` and `Options` of the input context `Gameplay` ([_Core_Module › Input](../Core/_Core_Module.md#input)) and decides between a press and a hold with `TapOrHold`, which the drop button of the backpack uses too. `PlayerInteractor` asks it once per frame, after the character has moved, and sends what was chosen.

| Input | What is sent |
| --- | --- |
| `Interact` goes down, the prompt has a press or a hold | `RequestUse` with that option, at once |
| `Interact` goes down, the prompt has both | Nothing yet, and the target is kept. Released within `TapSeconds`: `RequestUse` with the press. Still down after it: `RequestUse` with the hold. If a screen has taken the button away meanwhile, nothing |
| `Options` goes down, the target has one option | `RequestUse` with it |
| `Options` goes down, the target has several | Nothing yet: `OnListRequested`, and the interface opens the list ([_UI_Module › Options](../UI/_UI_Module.md#options)). `Choose` sends `RequestUse` with the row the player took |
| The button of an option that is held is released | `RequestStopHold` |

One intent serves all three: whether an option is done at once or held is a property of the option, which the host reads itself.

- **A local option is not sent.** `PlayerInteractor` raises `OnLocalOption` with the target and the option's ID, and whoever knows that target does what it says on this machine only: opens its interface, or goes on building. The target has nothing to carry out, so it needs no component on the network.
- **An option that is blocked is not sent.**
- **Several options** ([M_Targeting › Several Options](../../GDD/02_Systems/Interaction/M_Targeting.md#several-options)): a target writes them one after the other, in the order of the rows. `PlayerInteractor.Options` is the list of what can be done now, and says whether there are several. It is read anew with every scan, and `OnPromptChanged` comes for a change of the list too. An option that takes time is never in it; `OptionList.Refresh` asserts that such an option is the only one of its target.
- **Behind a screen the target is kept** for as long as it is in reach and offers something. So a unit that slides off a station in front of the player does not take the place of the station whose list is open.
- **A button of a map that is off reads released,** so a screen that opens ends a hold without knowing of it.

---

## Focus

A mode of the game can give the three inputs other targets for a while. Two do: building ([_Building_Module › Placing](../Building/_Building_Module.md#placing)) and the helpers mode ([_Transport_Module](../Transport/_Transport_Module.md#the-helpers-mode)).

- **`PlayerInteractor.Focus`** takes an `InteractionFocus`: the targets on another physics layer, or one target that does not stand in the world. `EndFocus` brings back the targets around the player.
- **The focus has an owner.** Whoever takes it says what to call when it is lost: when another mode takes it, or when somebody ends it. So each mode ends itself, no mode knows of another, and the building button only has to ask whether there is a focus (`HasFocus`).
- **Every other rule stays:** the scan and its score on another layer, only on the ground, the target that is kept during a hold and behind a screen. A target of a focus writes its options like any other, so the prompt and the host's check need nothing new.
- **A hold that runs ends,** because it belongs to what was the target before.
- **A target that stands in the world only for a mode** is on a child object with a layer of its own: the finder takes the one `IInteractable` on the object of a collider.

---

## Holds

**Key statements**
- `NetworkBar` is a bar that somebody fills. It replicates a `BarState`: the share that was done at one moment, the speed since then, and the host tick of that moment. Every peer counts the progress from the clock, so a message goes out only when the speed changes or the bar is full.
- `NetworkHold` says who holds and how fast the bar fills: each further player adds `ExtraPlayerSpeedBonus` of one player's speed. It is a field of the target, opened in `OnInjected`, and there is one hold at a target at a time. It replicates who holds and which option; how many may hold the target says for that option.
- The target says the rest, through `IContinuousInteractable`: `TermsOf(optionId)` answers on every peer how long the hold takes, for how many players it is, and whether it goes on with the next round (`HoldTerms.Once`, `HoldTerms.Repeating`, and `HoldTerms.Struck` for [Struck Holds](#struck-holds)). `BeginHold(optionId)` is called when a hold begins of which nothing is kept, for a target that begins a job with it. `CompleteHold(optionId, playerId)` is what a full bar does. A hold that does not repeat has ended by then, and nothing follows the call: a pooled object may despawn itself in it. A target whose repeating hold has nothing more to do calls `NetworkHold.EndAll` there, and everybody lets go.
- **Whose bar it is.** A hold has a bar of its own. A target whose job somebody else may do too gives the bar of that job instead (`IContinuousInteractable.GetBar`), as a station does where an imp can work ([_Processing_Module › Imps](../Processing/_Processing_Module.md#imps)). What is done belongs to the bar, so whoever fills it next goes on from there. `BeginHold` is called with every hold there, because the hold itself keeps nothing.
- Beginning another option while somebody holds the first is refused, and progress that was kept for another option is lost.
- `IsBusyFor(playerId)` is true when every place is taken and the player has none of them. A target writes `Busy` from it.
- A full bar is told to whoever fills it, and what is over counts for the next round. Of several rounds that a hitch of the host has swallowed only the last counts.
- While nobody fills it, a bar stays as it is for `ProgressRetentionSeconds` and is then empty. Every peer reads that from the clock, without a tick and without a message.
- `InteractionExecutor` owns the running hold of its player: one at a time. On the host tick it ends the hold when the `NetworkHold` says the player no longer holds, and when the player is out of reach.
- **The lease.** `InteractionExecutor` is an `IPlayerBound` ([_Core_Module › Leases](../Core/_Core_Module.md#leases)): when its player leaves, it ends the hold, and the target frees the place. A target needs no lease of its own for a hold.
- **Rooted.** Every frame `PlayerInteractor` roots its character ([_Movement_Module › States](../Movement/_Movement_Module.md#states)) exactly while the host says it holds and the button is still down. When the movement state becomes `Rolling` or `Airborne`, it stops the hold.

**Key decisions**
- Everything that two holds have in common is in `NetworkHold`, and a target holds only what differs: a dozen targets of `master` had a hold, and most wrote the same plumbing again.
- A field and not a base class, so that a target with a hold can have any base.
- The bar is a module of its own and not a part of the hold, because a station has two at once: one fills with its job while a player holds to load it.
- What the host says about a hold is a round trip behind the button. So the root follows both, the host's word and the local button, and a player who lets go or rolls is free in the same frame.

---

## Struck Holds

Design: [M_Continuous_Interaction › Holds That Strike](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md#holds-that-strike). Which targets have one, and what a strike does: [_Processing_Module › Strikes](../Processing/_Processing_Module.md#strikes).

**Key statements**
- `HoldTerms.Struck(seconds)` is a hold for one player whose bar begins anew while the button is down, and which keeps nothing once it is let go.
- **Letting go with the button** is told to the target: `InteractionExecutor.RequestStopHold` carries how high the bar stood for the player, and the host calls `IStruckInteractable.Strike(height)` after it has ended the hold. A roll, a screen, a way out of reach end the hold without a height, and the target hears nothing.
- **A full bar** is `CompleteHold`, as in every repeating hold.
- **Letting go when the bar was just full** is dropped (`NetworkHold.EndAt`): the two bars can differ by a tick, and the host has then made that strike already.
- **The bar the player sees is their own.** `PlayerInteractor.StrikeHeight01` counts on the player's machine from the moment the button became a hold; how long one bar takes the target says there too (`TermsOf`). It is null until the host has begun the hold, so one that is refused never shows, and again when the host has ended it. What the host says comes a round trip late, which is too late for a moment, so `Progress01` of a struck hold is 0. It always fills the bar of the hold itself, so what an imp has done of the job waits beside it.

**Key decisions**
- The bar starts on the client before the host knows of it, and letting go reaches the host as late as the start did, so both ends of the hold are off by the same time and both bars are of one length.
- The height is sent and not worked out by the host: what the player saw is what counts.

---

## Moving Units

Design: [M_Targeting › A Press](../../GDD/02_Systems/Interaction/M_Targeting.md#a-press) and [A Hold](../../GDD/02_Systems/Interaction/M_Targeting.md#a-hold). What a move is and who carries it out: [_Inventory_Module › Moving](../Inventory/_Inventory_Module.md#moving).

**Key statements**
- A target that moves units gets the acting player's inventory from `PlayerInventories` by the player ID: on a client for the prompt, on the host for the move ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)).
- `UnitOptions` holds what a target offers that moves units: `WritePress`, `WriteFill`, `WriteFillOption` and `WriteTakeStack`. Each writes options into the target's buffer from inventories and whether another player holds the target, so the rule of taking before giving and the reasons stand in one place and are tested without a scene.
- `WritePress` asks the inventory the target offers from for its first filled slot, and those it accepts into for the first stack of the backpack that any of them has room for ([M_Targeting › A Press](../../GDD/02_Systems/Interaction/M_Targeting.md#a-press)). It writes one press, possible or blocked. A target that only offers units and has none gets no press.
- **Several inventories that accept:** the target hands in an array that it keeps, a station its input and its fuel, a storage its one inventory, and a target that only gives an empty one. A unit that several of them take goes where fewer units like it lie, and into the first of them at a tie. Prompt and host ask the same code. A fill moves whole stacks. It goes unit by unit only while several inventories take the unit.
- `WriteTakeStack` is the options button: the first filled slot, as many units as the backpack has room for, and nothing where not one fits.
- `WriteFill` is the hold that gives as many units as fit. `WriteFillOption` is the same on the options button, done at once, for a target whose hold is another job. A target offers one of the two, so they share an ID.
- `CarryOut` moves what any of these offered, on the host with `InventoryTransfer`. A slot that the player picked in a window is no option, but it is carried out here too, from its `SlotMove` ([Storages](#storages)).
- **The blocked reasons:** `BackpackFull` where there is something to take; else `TargetFull` where the target accepts a stack of the backpack and has no room for it (`MoveRefusal.NoRoom`); else `NothingToGive`. A fill takes nothing, so it has only the last two.
- The option IDs are fixed in `UnitOptions`, one set for every target that moves units: taking a unit, giving one, filling, taking a stack. An ID that `CarryOut` does not know moves nothing, so a target's own options need other numbers.
- An option says what it is about: `InteractionOption.About(unit, count)` adds the unit, whose name the interface writes ([_UI_Module › Names of Units](../UI/_UI_Module.md#names-of-units)), or `About(objectKey)` something else that has a name, and where a whole stack is taken how many units it would be. The prompt shows both ([_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt)).
- `LooseStackTarget` is the target of a loose stack: a component on `PF_LooseStack` beside Inventory's `LooseStack`. It has a stack and no slots, so it writes its options itself (`WriteOptions`), with the IDs of `UnitOptions`. A pile takes longer than another stack ([Data](../Inventory/_Inventory_Module.md#data)), and a stack of one unit has no hold, so that the press does not wait for the tap time.
- The object of a loose stack is pooled and goes when its last unit is taken, so whatever takes units comes last in a method.

**Key decisions**
- The stack is Inventory's and its target is Interaction's, because Interaction references Inventory and never the reverse: Inventory knows no targets.
- Taking and giving are two options, so that of two players who press at once the second cannot undo the first.
- The prompt and the host's check ask the same questions of the same replicated slots (`SlotInventory.RoomFor`, `RefusalFor`, `CountOf`), so they agree on what a press would move.

---

## Storages

Design: [M_Material_Storage](../../GDD/02_Systems/Inventory/M_Material_Storage.md).

**Key statements**
- `MaterialStorage` is the one class for all five storages, and for the leftover tray of a station: a target with one `NetworkInventory` and one `NetworkHold`. It moves nothing itself: its press and its fill are those of `UnitOptions` ([Moving Units](#moving-units)), and `InventoryTransfer` carries them out.
- **Its option is a local one** (`OpenOption`), always offered: the interface opens the window ([_UI_Module › Storage](../UI/_UI_Module.md#storage)). A storage that only gives has none and offers `WriteTakeStack` in its place.
- **What has such a window** is an `ISlotWindow`: it has the slots to show, or null where the target has no window. The storages have one, and the stations that make components, the assembly bench among them ([_Processing_Module › Windows](../Processing/_Processing_Module.md#windows)).
- **A move in the window** is a `SlotMove`: the direction, the slot, the unit the player saw there, and whether the whole stack goes. `PlayerInteractor.Move` asks for it. The host checks the reach as for any intent (`InteractionExecutor`), has `UnitOptions` carry the move out, and moves nothing if the slot holds units that are not equal to the one that was seen (`ItemValue.StacksWith`). Filter, room and clocks are those of every move.
- What the storages differ in is data: the `InventoryDefinition` with its slot count, its filter, the clock it holds up and whether it keeps to its first material ([_Inventory_Module › Data](../Inventory/_Inventory_Module.md#data)); a name key; and the prefab.
- What lies in it is shown by Inventory's `SlotsView`: one unit of each stack at the place of its slot. The storage opens it with its slots and the presenter in `OnInjected`, on every spawn. The prefab has one place for each slot.
- A storage can only give (`OnlyGives`, set on the prefab): then it has no fill and takes nothing from a player, and something else puts units in, as a station does with its tray.
- The hold of one player blocks only the hold: a press and the window work meanwhile, and several players may have the window open. The host does not know who has.
- The storages are the prefabs `PF_Shop_RawShelf`, `PF_Shop_Rack`, `PF_Shop_LiddedPot`, `PF_Shop_Bin` and `PF_Shop_Tank`, of white blocks that are told apart by their outline. They stand where the team builds them ([_Building_Module](../Building/_Building_Module.md#pieces)).

**Key decisions**
- The storage is Interaction's, though its design stands with the inventories: it is a target, and Inventory knows no targets.
- A move in the window is an intent of its own and no option: options are what the prompt lists, and a slot of a storage and one of the backpack times two amounts would be dozens of them.
- The intent carries what the player saw, because the slot is only a place: by the time it arrives another player may have emptied and filled it.
- No definition of its own for a kind of storage: the two values besides the inventory stand on the prefab, and nothing lists the kinds yet ([Waits](#waits-for-later-steps)).

**Saving:** a storage is a part of its piece, and so is a leftover tray ([_Building_Module › Saving](../Building/_Building_Module.md#saving)). It saves its one inventory with `SlotSaver`.

---

## Handing Over

A target can have a screen in which a player picks a unit of the backpack and says what it is for: at the mailbox a weapon and the letter it answers ([_Orders_Module › Delivery](../Orders/_Orders_Module.md#delivery)), at the lectern a weapon and the research it pays for ([_Progression_Module › The Armoury](../Progression/_Progression_Module.md#the-armoury)). Or the player picks something that is no unit: a research, or goods of the merchant.

- **Such a target is an `IHandOverTarget`.** Its screen opens with a local option, and `PlayerInteractor.HandOver` sends what was picked: the slot of the backpack, the unit the player saw there, and a number that says what it is for. Only the target knows what the number means.
- **The host checks** the reach, as for any intent, and that the slot still holds units equal to the one that was seen. Then the target gets it (`HandOver`) and uses the unit up, or leaves it where it is.
- **For what is no unit** the target is an `IPickTarget`, and `PlayerInteractor.Pick` sends two numbers: what was picked, and what the player saw beside it, such as the price. The host checks the reach; the target asks again whether that can be done, and compares what was seen with what is.

**Key decisions**
- An intent of its own and no option, for the same reason as a [move in a window](#storages).
- One contract and not an RPC of the mailbox: reach and the unit that was seen are checked in one place, and every further target of this kind only says what the numbers mean.

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `InteractionExecutor.RequestUse` | Owner → host | The player uses an option | Target, option ID |
| `InteractionExecutor.RequestMove` | Owner → host | A click in the window of a storage | Storage, and the fields of the `SlotMove` |
| `InteractionExecutor.RequestHandOver` | Owner → host | A unit was picked in the screen of a target that takes it for something | Target, slot, the unit that was seen, what it is for |
| `InteractionExecutor.RequestStopHold` | Owner → host | The button is released, a roll, a screen | How high the bar of a struck hold stood when the button was let go |

- **Authority:** the host. It looks the option up in the target's list again and carries it out only if it is there, available and not local, and if the target is in reach. An option that is held begins the player's hold; any other is done at once.
- **Replicated state:** `InteractionExecutor.IsHolding`, which the host writes, and whatever a target replicates of itself, its `NetworkHold` included. A target's `GetOptions` reads only that, and the replicated slots of the acting player's inventory.
- **Late join:** a joiner gets every target as it is, because a target's state is replicated state.
- **Disconnect:** the lease ends the leaver's hold ([Holds](#holds)).
- **Two players at once:** the host carries out intents in the order they arrive. A target whose use has two outcomes gives each its own option ID. The second of two equal intents then names an option the target no longer offers and is refused, so it cannot undo the first.
- **Bandwidth:** one small message per use, one more when a hold is let go, and a target's bar when its speed changes and when it is full.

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
| `PlayerInteractor.OnPromptChanged` | The local player's prompt or list of options is another one than before | The interaction prompt ([_UI_Module](../UI/_UI_Module.md#interaction-prompt)) and the list of options ([Options](../UI/_UI_Module.md#options)) |
| `PlayerInteractor.OnListRequested` | The options button went down at a target with several options | `GameScreens`, which opens the list ([_UI_Module › Navigation](../UI/_UI_Module.md#navigation)) |
| `PlayerInteractor.OnLocalOption` | The local player chose a local option | `GameScreens`, which opens the interface of that target ([_UI_Module › Navigation](../UI/_UI_Module.md#navigation)); `PiecePlacer` ([_Building_Module › Placing](../Building/_Building_Module.md#placing)) |

---

## Adding a Target

1. **The component** implements `IInstantInteractable`, `IContinuousInteractable` or both, or `IInteractable` alone when every option of it is local. One that the host changes derives from `AbstractInjectedNetworkBehaviour`.
2. **Its options** are written from replicated state only, most important first, each with an ID of its own per outcome ([Networking](#networking)). The four factories of `InteractionOption` say what can be offered. A target that holds units writes its press and its fill with `UnitOptions` ([Moving Units](#moving-units)).
3. **A hold** is a `NetworkHold` field, opened in `OnInjected` ([Holds](#holds)). The target gives its terms, may begin its job with the hold, and does what a full bar does.
4. **Its collider** is on the same object as the component, on the layer `Interactable`.
5. **Its words:** a name key, verb keys and, for a new reason, a `blocked.<reason>` key in `GameTexts` ([_UI_Module › Interaction Prompt](../UI/_UI_Module.md#interaction-prompt)).
6. **A networked prefab** needs **Generate** on `Settings_NetworkPrefabs` ([_Networking_Module › Setup](../Networking/_Networking_Module.md#setup)).

`TestGate`, `TestCrank` and `MaterialStorage` are the examples.

---

## Test Targets

Two targets of white blocks stand in the `Workshop` scene under `Test_Targets`, so that every part of this module that moves no items can be tried before the game's own targets return ([Rebuild_Plan › Step 3](../../Development_Phases/Rebuild_Plan.md#step-3-what-was-left-out)). Their code is in `Armotheca.DevTools`, which a release build does not have: before one is made the targets leave the scene.

| Target | Offers | Shows |
| --- | --- | --- |
| `Test_Gate` (`TestGate`) | Press: `Open` or `Close`, for everyone. Option: `Lock` while closed, `Unlock` while locked. A locked gate blocks `Open` with `Locked` | An instant use that is replicated, a blocked press, an option that is done at once |
| `Test_Crank` (`TestCrank`) | Hold: `Turn`, for two players at once; each round counts a turn. Held option: `Unwind`, for one player, while it has turns and nobody holds | A hold that repeats, players holding together, `Busy`, kept progress, a held option |

When each goes: [Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#step-3-what-was-left-out). The loose stacks around the targets are real targets on test content.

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
// Interaction/Runtime/IContinuousInteractable.cs
namespace Armotheca.Interaction
{
    /// <summary>
    /// Has options that are held. The target says how each is held, and does what begins with it and what a full bar does; everything else
    /// about it, such as who holds and how far it is, the NetworkHold knows, which the target declares as a field.
    /// </summary>
    public interface IContinuousInteractable : IInteractable
    {
        /// <summary>Always the same one. A method, because PurrNet takes a property for a module that somebody forgot to register.</summary>
        NetworkHold GetHold();

        /// <summary>
        /// On every peer: how a hold of this option is held that begins now. Reads replicated state only and changes nothing; the answer may
        /// differ from one time to the next.
        /// </summary>
        HoldTerms TermsOf(byte optionId);

        /// <summary>
        /// On every peer: the bar that a hold fills here, for a target with a job that somebody else may fill too. It is kept and lost with the
        /// job, whoever holds. Null where the bar is that of the hold, as it always is for one that is struck. A method, for the same reason.
        /// </summary>
        NetworkBar GetBar()
        {
            return null;
        }

        /// <summary>
        /// Host: a hold of this option begins, and the hold has kept nothing of an earlier one: where the target gives the bar, that is every
        /// time. For a target with a job that starts with the hold, or with somebody else at it who stops now.
        /// </summary>
        void BeginHold(byte optionId)
        {
        }

        /// <summary>
        /// Host. The bar is full, and a hold that does not repeat has ended already: the object may despawn itself in here. One that repeats
        /// goes on, unless the target ends it here with NetworkHold.EndAll because there is nothing more to do. The player is the one who
        /// holds, or the first of them.
        /// </summary>
        void CompleteHold(byte optionId, ulong playerId);
    }
}
```

```csharp
// Interaction/Domain/InteractionOption.cs
using System;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    /// <summary>One thing a target offers a player right now.</summary>
    public readonly struct InteractionOption : IEquatable<InteractionOption>
    {
        /// <summary>The room for options in every buffer that is handed to a target.</summary>
        public const int MaxPerTarget = 16;

        public bool IsAvailable => Blocked == BlockedReason.None;

        public readonly byte Id; // stable per object type; sent in the intent
        public readonly InteractionTrigger Trigger;
        public readonly string VerbKey; // text key: "verb.open"
        public readonly BlockedReason Blocked;

        /// <summary>It is done on the machine of the acting player only, as opening a window is. The host has no part in it.</summary>
        public readonly bool IsLocal;

        /// <summary>It runs while its button is held: every hold, and an option of the options button that takes time.</summary>
        public readonly bool IsHeld;

        /// <summary>The unit that it is about, without its clock: only what it is counts here. None where it is about no unit.</summary>
        public readonly ItemValue Unit;

        /// <summary>Text key of something else that it is about, or null.</summary>
        public readonly string ObjectKey;

        /// <summary>How many units a hold or the options button would take now, or 0 where the number says nothing.</summary>
        public readonly int Count;

        private InteractionOption(
            byte id,
            InteractionTrigger trigger,
            string verbKey,
            BlockedReason blocked,
            bool isLocal,
            bool isHeld,
            in ItemValue unit = default,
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
            Unit = unit;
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

        /// <summary>For the options button, and it takes time. It is always the only option of its target: a list cannot offer it.</summary>
        public static InteractionOption HeldOption(byte id, string verbKey)
        {
            return new InteractionOption(id, InteractionTrigger.Options, verbKey, BlockedReason.None, false, true);
        }

        /// <summary>The same option, and which unit it moves.</summary>
        public InteractionOption About(in ItemValue unit, int count = 0)
        {
            return new InteractionOption(Id, Trigger, VerbKey, Blocked, IsLocal, IsHeld, unit.WithClock(0), null, count);
        }

        /// <summary>
        /// The same option, and what it is about that is no unit, such as the work of a station. Null where only the number is told.
        /// </summary>
        public InteractionOption About(string objectKey, int count = 0)
        {
            return new InteractionOption(Id, Trigger, VerbKey, Blocked, IsLocal, IsHeld, ItemValue.None, objectKey, count);
        }

        public bool Equals(InteractionOption other)
        {
            return Id == other.Id && Trigger == other.Trigger && VerbKey == other.VerbKey && Blocked == other.Blocked && IsLocal == other.IsLocal && IsHeld == other.IsHeld &&
                   Unit.Equals(other.Unit) && ObjectKey == other.ObjectKey && Count == other.Count;
        }

        public override bool Equals(object other)
        {
            return other is InteractionOption option && Equals(option);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(HashCode.Combine(Id, Trigger, VerbKey, Blocked, IsLocal, IsHeld), Unit, ObjectKey, Count);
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
        Options = 2 // the options button: everything else, from a list where there are several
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
        NothingToGive = 4, // no stack in the backpack is accepted here
        TargetFull = 5, // one is accepted, and the target has no room for it
        UnitsMissing = 6, // this one and the next five: why a station cannot begin its job
        OutputFull = 7,
        TrayFull = 8, // the one for leftovers
        NoFire = 9,
        PartFull = 10, // the component there carries two other modifiers
        CarriesIt = 11, // it carries this modifier already
        NoRoom = 12, // this one and the next four: why a station or a storage cannot be set down
        SomebodyThere = 13,
        BlocksTheWay = 14, // the cell in front of it or of another one, or it cuts something off
        TooFarAway = 15,
        PriceMissing = 16,
        NoHelper = 17, // this one and the next: why no helper can be set here
        PlacesTaken = 18,
        InTheWay = 19, // this one and the next three: why the line of a helper cannot be laid, or TooFarAway
        CrossesLine = 20,
        TakesNothing = 21, // the target has no use for what would come
        NoTarget = 22,
        NotResearched = 23, // what a player wants to build
        SoldOut = 24, // this one and the next two: why it cannot be bought
        GoldMissing = 25,
        NoRoomForIt = 26 // in the backpack, for all the units that are bought together: there may be a free slot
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
        public readonly InteractionOption? Option; // of the options button; the first of them where there are several

        private InteractionPrompt(string targetNameKey, InteractionOption? press, InteractionOption? hold, InteractionOption? option)
        {
            TargetNameKey = targetNameKey;
            Press = press;
            Hold = hold;
            Option = option;
        }

        /// <summary>The first option of each input is the one it reaches: a target writes them in the order of importance.</summary>
        public static InteractionPrompt Of(string targetNameKey, InteractionOption[] options, int count)
        {
            return new InteractionPrompt(
                targetNameKey,
                FindFirst(options, count, InteractionTrigger.Press),
                FindFirst(options, count, InteractionTrigger.Hold),
                FindFirst(options, count, InteractionTrigger.Options)
            );
        }

        private static InteractionOption? FindFirst(InteractionOption[] options, int count, InteractionTrigger trigger)
        {
            for (var i = 0; i < count; i++)
            {
                if (options[i].Trigger == trigger)
                {
                    return options[i];
                }
            }

            return null;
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
| `Interaction/Domain/BarState.cs` | How far a bar was at one moment, and how fast it has filled since |
| `Interaction/Runtime/NetworkBar.cs` | A bar on the network that somebody fills: the progress, keeping and losing it, telling when it is full |
| `Interaction/Data/InteractionSettings.cs` | The type of the asset `Settings_Interaction` |
| `Interaction/Runtime/InteractionLayers.cs` | The layer `Interactable` and its mask |
| `Interaction/Runtime/PlayerInteractor.cs` | The local player's side: passes on the target and the prompt, sends the intents, follows a hold, roots the character |
| `Interaction/Runtime/TargetFinder.cs` | The target of the local player and its prompt: the physics query, the score of a candidate, when to scan, and whether the prompt is another one |
| `Interaction/Runtime/InteractionFocus.cs` | What the inputs act on in place of the targets around the player ([Focus](#focus)) |
| `Interaction/Runtime/InteractionButtons.cs` | The two buttons and the names of their actions: which option they choose, and whether a button is pressed or held |
| `Interaction/Runtime/InteractionExecutor.cs` | The host's side: the check of an intent, the running hold, the lease |
| `Interaction/Runtime/UnitOptions.cs` | What a target offers that moves units: the press, the fill and the taking of a stack; carries it out on the host |
| `Interaction/Domain/TapOrHold.cs`, `TapDecision.cs` | Whether one button is tapped or held, and the answer |
| `Interaction/Runtime/NetworkHold.cs` | The hold at a target on the network: who holds, how fast, the end |
| `Interaction/Domain/OptionList.cs` | What the options button can do at the target, for a list a player chooses from |
| `Interaction/Domain/HoldTerms.cs` | How a hold is held: how long, for how many players, whether it repeats |
| `Interaction/Runtime/LooseStackTarget.cs` | The target of a loose stack and what it offers: taking one unit, taking the stack, sweeping up a pile |
| `Interaction/Runtime/MaterialStorage.cs` | The target of a storage, with its inventory and its hold |
| `Interaction/Domain/IHandOverTarget.cs`, `IPickTarget.cs` | A target that takes a unit a player picks in its screen, and one where a player picks something else ([Handing Over](#handing-over)) |
| `Interaction/Domain/SlotMove.cs`, `ISlotWindow.cs` | What a player asks for in the window of a target, and the slots that window shows |
| `Interaction/Runtime/IStruckInteractable.cs` | A target that is told of a strike |
| `Interaction/InteractionPlayerInstaller.cs` | Registers in the local player scope: the `PlayerInteractor`, and hands it the character's `InteractionExecutor` |
| `Interaction/InteractionSessionInstaller.cs` | Registers in the session scope: `InteractionSettings` |
| `Interaction/AssemblyInfo.cs` | Lets the EditMode tests advance a hold, read the options of a loose stack and carry out a picked move |
| `Interaction/Armotheca.Interaction.asmdef` | The assembly of the module; references Core, Movement, Inventory, PurrNet, VContainer and the Input System |

The test content, in `Armotheca.DevTools`:

| File | What it holds |
| --- | --- |
| `DevTools/Targets/TestGate.cs`, `TestCrank.cs` | The [test targets](#test-targets) |

---

## Testing Notes

- **EditMode (`InteractionTests`):** the values of `Settings_Interaction` are those of the balancing sheet, read from the doc, row for row (`HostReachTolerance` is technical and not in the sheet); of two candidates the closer wins, one the player faces beats a slightly closer one at the side, one behind loses; the prompt takes the first option of each trigger, has nothing for an input the target does not offer, and keeps a blocked option with its reason; the factories make only the combinations the design has.
- **EditMode (`TargetFinderTests`):** with real colliders and the character's prefab: what stands ahead is the target and its prompt is told once; what is out of reach is none; the one the player faces wins over a closer one at the side; a target that is destroyed is none any more.
- **EditMode (`NetworkHoldTests`),** without a network: who may join, and that another option is refused while one is held; kept progress goes on for the same option and is lost to another; a hold that is done once has ended when the target is told, one that repeats goes on until the target ends it; `Busy` for those without a place; two players are faster by the bonus; a bar that the target gives, and a struck hold beside it.
- **EditMode (`OptionListTests`):** the list holds the options of the options button in their order and none that takes time, and tells whether anything in it has changed.
- **EditMode (`NetworkBarTests`),** without a network: a bar fills at its speed, also when that changes in the middle; what is done is kept within the retention and gone after it; whoever comes in time goes on, and the time starts anew; what is over at a full bar counts for the next round, and missed rounds do not.
- **EditMode (`UnitOptionsTests`):** a press takes before it gives; it gives the first stack the target accepts; of two inventories that take a unit the one with fewer of it gets it, and a fill shares by the same rule; a target that only gives offers no giving and no fill; each blocked reason, and when a target is full rather than nothing there to give; the fill and its reasons; the options button takes the first stack or as many units of it as fit, and is not offered where none fits; every outcome has an ID of its own. `InteractionTests` also check that what an option is about counts when two are compared.
- **EditMode (`UnitMovesTests`):** the host moves what each option offers.
- **EditMode (`SlotMoveTests`):** a picked slot goes to the other side as a stack, as far as it fits, or as one unit, and nothing moves where other units lie than the player saw or the other side refuses them.
- **EditMode (`LooseOptionsTests`):** at a loose stack a pile has only the sweeping and a single unit only the press, the hold tells how many units it would take, and `Busy` gives way to the reason of the backpack.
- **EditMode (`TapOrHoldTests`):** a button that is let go within the tap time was tapped, one still down after it is held, each is told once, and a cancelled one is neither.
- **EditMode (`ContentTests`):** every target of the `Workshop` has its collider on its own object, on the layer `Interactable`; every storage has a name and one place for each of its slots. That the installers are listed and everything is registered is checked with the containers ([Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes)).
- **PlayMode (`InteractionTests`):** a host alone, with real key presses. At the gate the prompt shows the press and the option, `E` opens it and the verb changes, a locked gate blocks the press and `E` does nothing. A local option opens its screen at the mailbox ([_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes)). In the air and with nothing in reach there is no prompt.
- **PlayMode (`HoldTests`):** a host alone at the crank, with real key presses. A hold makes progress and roots the character, releasing ends it and keeps the progress, a roll ends it and leaves the character free, a screen that opens ends it, a full hold counts a turn, and holding `F` unwinds.
- **PlayMode (`LooseStackTests`, `StorageTests`):** a host alone, with real key presses. A press takes one unit of a loose stack and the prompt names it; a tap takes one unit and a held button the whole stack, at a target that offers both; a pile offers only the sweeping; a full backpack blocks with its reason; a stack that was taken whole, dropped and taken again is a pooled object used twice. At the Rack a press gives into it and the next takes back, while the clock of the unit goes on; a hold fills it with the first material only, and once it is full the prompt says so. The window: [_UI_Module › Testing Notes](../UI/_UI_Module.md#testing-notes).
- **PlayMode (`OptionsScreenTests`):** a target of its own with local options, by key press: the options button opens the list and once more does the first row; a row does its option and going back none; a single option is done at once; the selection stays on its option when others come and go, and without it the button does nothing; the list closes when nothing is left, when the target is gone and out of reach, and stays with its target when another one comes closer.
- **PlayMode, second process (`TwoPlayerTests`):** the test client joins with `-bot gate` and the host sees the gate open; with `-bot hold` the host sees the guest at the crank and rooted, and when the client's process is killed, the place at the crank is free and the member list has shrunk.
- **Not tested:** `Busy` at a loose stack or a storage in a running game, which needs a second player who holds; two players pressing at the same moment; a hold that ends because the player is pushed out of reach, since nothing pushes; latency.

---

## Waits for Later Steps

What `Scripts/Interaction` holds on `master` and does not hold here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The targets that hold items:** sockets, weapon racks and the shelves of the hall, each with its system.
- **In the code of storages:** the list of all storages, which the supply hatch asks; the label with the name and the number of units.
- **Further blocked reasons:** each with the target that gives it.
- **A target that goes before all others:** with the first action that one finishes.
- **A hold that confirms something and starts over when let go:** with its first user.
- **The list of the characters in a session:** with the first system that asks for a teammate's character.
- **A check of the line of sight on the host:** `master` named it and did not build it. Decide with the first wall a target can stand behind.

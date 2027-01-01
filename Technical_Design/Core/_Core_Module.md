---
id: _Core_Module
type: module
module: Core
namespace: Armotheca.Core
status: Draft
---

# Core Module

> **Design:** technical-only (no GDD system) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [The Host Clock](#the-host-clock) · [Leases](#leases) · [Input](#input) · [Key Bindings](#key-bindings) · [User Settings](#user-settings) · [Saving](#saving) · [Texts](#texts) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

What every other module builds on, defined once. Every module may depend on Core; Core depends on no module, only on PurrNet, VContainer, UniTask and Unity's Input System.

| Part | For | Where |
| --- | --- | --- |
| Containers, installers, injection of networked objects | Every module that registers or needs a service | [Dependency_Injection](Dependency_Injection.md) |
| `IHostClock`, `HostClock` | Every rule and timer that runs on host time | [The Host Clock](#the-host-clock) |
| `IPlayerBound`, `PlayerBindings` | Whatever the host holds for a player, and Networking, which says when a player leaves | [Leases](#leases) |
| `InputService`, `InputContext` | Everything that reads the player's input, and whatever decides what the input is for at the moment | [Input](#input) |
| `InputBindings`, `BindingRules`, `BindingSlot`, `BindingRefusal`, `ButtonNames` | The controls screen, which changes a player's buttons, and every prompt, which names them | [Key Bindings](#key-bindings) |
| `UserSettings`, `UserSettingsService` | The preferences of one machine | [User Settings](#user-settings) |
| `PlayerName` | The settings and the lobby's roster, which both take names from outside | [User Settings](#user-settings) |
| `GameTexts` | Every text a rule names by key | [Texts](#texts) |
| `ItemValue`, `ItemStack`, `ItemCategory`, `MaterialState`, `MaterialConditions`, `ItemDefinition`, `ItemCatalog` | Every module that reads a unit or a stack of an item. They are in Core because Networking, below Inventory, compares the catalogs of two peers, and because the two values are what is replicated | [Items](../Inventory/Items.md) |

**Topics**
- [Dependency_Injection](Dependency_Injection.md): the containers, how PurrNet-spawned objects are injected, the rules.

---

## Technical Specifications

- **Ticks from seconds round up,** and are never negative: a duration never becomes zero ticks.
- **Seconds until and since a tick are never negative:** a client's clock can be a little behind the host's.
- **A player name** is at most 16 characters, without `<` and `>` (they would start a rich-text tag in a label), and never empty: a name with nothing left becomes the default name.
- **Settings** are one JSON string under the `PlayerPrefs` key `armotheca.settings`.

---

## The Host Clock

**Key statements**
- `IHostClock` is host time for rules and timers: the current tick, and the conversion between ticks and seconds.
- `HostClock` implements it over PurrNet's tick module and tick rate. It is the only place that converts. It divides ticks by the tick rate and never multiplies by the length of a tick: that is rounded, and ten minutes would show as 10:01.
- It is a session service: it exists while a session's scene is loaded, on every peer. On a client `Tick` is the tick PurrNet has synced from the host.
- Without a running network `Tick` is 0.

**Key decisions**
- Rules must not read `Time.time` ([Gameplay_Architecture §7](../Architectures/Gameplay_Architecture.md#7-inputs-to-rules)), and tuning values are in seconds, so one service has to turn one into the other.
- The interface lies in `Domain/` and holds no PurrNet type, so a rule can be given a fake clock in an EditMode test.

---

## Leases

**Key statements**
- An `IPlayerBound` is a host-side object that holds something for a player: a work lock, a place at a hold, a membership.
- `PlayerBindings` is the list of every such object that is alive on the host. It is a session service. An owner that registers twice is still released once.
- A networked component that implements `IPlayerBound` is registered and unregistered by its base class, `AbstractInjectedNetworkBehaviour`, on the host, while it is spawned. It only has to implement the interface.
- **When a player leaves,** `SessionService` raises `OnPlayerLeaving` on the host, while the player's objects still exist. The session's `LeaseReleaser`, in Networking, passes it on to `PlayerBindings.ReleaseAll(playerId)`, which calls `ReleasePlayer` of every owner once.
- `PlayerBindings.Nobody` is the ID no player has.

**Key decisions**
- A disconnect must free everything a player held, and Networking, which notices the disconnect, cannot know the modules that hold things. That every host-side lock is a lease is the rule of [Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle).
- `ReleasePlayer` must be safe for a player who holds nothing there, so the caller needs no list of who holds what.
- `ReleaseAll` walks the list backwards and checks its bounds, because a release may despawn an owner, which unregisters it.

The first lease is the `InteractionExecutor` of a player's character: it ends the hold of a player who leaves ([_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)).

---

## Input

**Key statements**
- `InputService` is a root service. It owns a copy of the input actions asset `IA_Player`, so nothing done at run time, such as turning a map on, touches the project's asset.
- An `InputContext` says what the input is for at a moment: the one action map that is on, and whether the pointer is locked and hidden. An action of a map that is off reads zero, so a reader does not ask whether its context is on.
- The service holds a stack of contexts and the top decides. `Push(context)` puts one on top. `Pop(context)` takes the topmost entry of that context away, wherever it lies, so two users can leave in any order.
- With an empty stack no action map is on and the pointer is free.
- `Find(context, action)` gives an action of the context's map by its name. A reader calls it once and keeps the action; the name of the map stands in `InputContext` alone.
- Two contexts exist. `Gameplay`, with the map `Player` and a locked pointer: the local player's character pushes it while it exists ([_Movement_Module › The Player Character](../Movement/_Movement_Module.md#the-player-character)). `Interface`, with the map `Interface` and a free pointer: the navigation of the interface pushes it while a screen is open ([_UI_Module › Navigation](../UI/_UI_Module.md#navigation)).
- In batch mode the pointer is left alone.

**The actions** of the asset `IA_Player`. An action that exists on `master` keeps its ID from there, so that a button a player saved with one build fits the other:

| Map | Actions | Read by |
| --- | --- | --- |
| `Player` | `Move`, `Look`, `Sprint`, `Jump`, `Roll` | Movement |
| `Player` | `Interact`, `Options` | Interaction |
| `Player` | `Turn` | Building |
| `Player` | `Pause`, `Backpack`, `Build` | UI. On `master` `Pause` had a map of its own that was always on; one map is on per context now |
| `Interface` | `Back`, `Backpack`, `Build`, `Options`, `Drop` | UI. `Backpack` and `Build` close what the action of the same name in `Player` opens; `Build` only on the keyboard ([Key Bindings](#key-bindings)). `Options` does the selected row of the list that its namesake opens. `Drop` has the ID of `master`'s drop key, which was a key of the game there |

The interface itself is steered by uGUI's own actions (navigate, submit, click), which belong to no context.

**Key decisions**
- Several things will want the input at once: the character, a screen over it, a list over the screen. A stack answers who has it without any of them knowing the others ([Presentation_Architecture §3](../Architectures/Presentation_Architecture.md#3-input)).
- A context is data, not an enum with a switch, so a new one changes no code of the service.
- It lives in Core because what decides the context, the character and the navigation of the interface, lies in other layers than what reads the input.

---

## Key Bindings

**Key statements**
- Two root services share the work: `InputBindings` changes the buttons, `ButtonNames` says what they are called.
- `InputBindings` loads the player's own buttons into the service's copy of the actions when it starts, and saves them with the user settings whenever one changes.
- **A slot** (`BindingSlot`) is one row of the controls screen: an action with the place of its keyboard and mouse binding and of its gamepad binding. `BindingRules.SlotsOf` makes the slots of two sets: from the map `Player` one for every button action and one per direction of `Move` for the keyboard, and from the map `Interface` one for every button action a screen has of its own, which today is `Drop`.
- **An action of a screen that is named like one of the game follows it** and has no row: `Interface/Backpack` closes what `Player/Backpack` opens, `Interface/Options` goes on with what `Player/Options` began, and one row changes both (`BindingSlot.Follower`). Such a row lives in both maps (`BindingSlot.MapsFor`), on each device for which the follower has a button. `Interface/Build` has none on a gamepad, because its button there, the D-pad, moves through a menu.
- **Which actions have no slot, and the swap of a button that is taken,** are the rules of the controls screen ([UI_Controls](../../GDD/05_UI/Screens/UI_Controls.md#states)). In code: `Pause` and `Back` are named as fixed, a value action without directions gets no slot by itself, and `BindingRules.Assign` swaps within one device and within the maps the row lives in, because a button may do one thing in the game and another in a screen.
- **The buttons a row cannot take** are one rule, `BindingRules.RefusalOf`, which answers with the reason as a `BindingRefusal` ([UI_Controls](../../GDD/05_UI/Screens/UI_Controls.md#states)) and looks at every map the two rows live in. While a new button is awaited a refused one is taken out of what the Input System has heard, `InputBindings.Refusal` tells the reason, and the waiting goes on. So no change can put a row on a fixed button or two rows of one map on one button.
- **`Listen(slot, gamepad)`** waits for the next button of that device, with the action off meanwhile: the Input System changes no action that is on, and the map `Interface` is on behind the controls screen. `Cancel` ends the waiting and changes nothing, and so does Escape on the keyboard and Start on a gamepad. `Reset` gives every action the button of the project.
- **A new button counts after a quarter of a second,** when the click that chose the row is over. Sticks, the mouse wheel and the movement of the mouse are no buttons.
- **`IsListening`** is true while a button is awaited and in the frame the waiting ended. `BackKey` asks it first, so the key that cancelled does nothing else.
- **`ButtonNames.UsesGamepad`** follows the device of the last action that was performed. `ButtonNames.OnChanged` follows `InputBindings.OnChanged`, and also tells a change between keyboard and mouse and a gamepad.
- **`ButtonNames.NameOf(action)`** is the short name of the action's button for the device in use: "E", or "X" on a gamepad. Names are kept until the next `ButtonNames.OnChanged`. The controls screen, which shows both devices, asks for the name of one binding instead.

**Key decisions**
- Both services lie in Core because three layers need them: the settings screen changes buttons, prompts name them, and the input service owns the actions.
- `BindingRules` is a plain static class in `Domain/`, so the rows and the swap are tested without a device.
- The buttons are saved as the Input System's own text of overrides, inside the user settings: one place for everything a machine remembers.
- A build of `master` on the same machine saves buttons of actions this branch does not have. The Input System leaves those out with a warning each, and the first save here drops them.

---

## User Settings

**Key statements**
- `UserSettings` is the data: the player's name, the master volume, the look sensitivity and whether looking up and down is inverted, fullscreen, VSync, the quality level, the last address joined and the player's own buttons ([Key Bindings](#key-bindings)).
- `UserSettingsService` loads it when it is created, applies it and saves it. It is a root service; `Current` holds the values to read.
- `Change(edit)` is the one way to change a value and keep it: it runs the edit, cleans the name, applies everything, stores the values and raises `OnChanged`. The write to disk happens once, when the service is disposed with the application, and not at every step of a slider. A process that is killed loses what was changed in that run.
- The one exception is `-name` on the command line of a build: it sets the player's name for one run without saving it ([_Networking_Module › Application Flow](../Networking/_Networking_Module.md#application-flow)). A `Change` in the same run saves all values, this name included.
- `Apply` sets the listener volume, the quality level and VSync, and fullscreen outside of the Editor and of batch mode. `AppFlow` calls it once at start.
- A build in batch mode is held to 60 frames per second, with VSync off, since the limit counts only without it: without a screen nothing else limits it, and a headless test client would use a whole core.
- A machine without a name gets the default name of `GameTexts` and three random digits. A quality level of -1 means the project's default.
- Settings are local and never replicated. The name reaches other players through the lobby's hello ([_Networking_Module](../Networking/_Networking_Module.md#the-lobby)).

**Key decisions**
- `PlayerPrefs` and not a file: the values are few, and they belong to the machine, not to a save.
- `UserSettings` is a class with public fields, because `JsonUtility` writes those and an edit is a few assignments.

**The key of the player** lies beside the settings, in an entry of its own: a random text that is made on first use. A saved workshop knows a player by it ([Saving](#saving)). It is in no settings object, because a build of `master` on the same machine would drop it when it writes the settings.

`PlayerName.Clean` is the rule for a name, a static function in `Domain/`. `UserSettingsService` applies it to the player's own name, and `LobbyRoster.TryAdd` to every name the host receives.

---

## Saving

Design: [M_Workshop_Save](../../GDD/02_Systems/Progression/M_Workshop_Save.md).

```mermaid
classDiagram
    direction LR
    class ISaved {
        <<interface>>
        SaveId : string
        Capture() string
        Restore(saved)
    }
    class SessionSave {
        <<session, host>>
        Register(section) bool
        Unregister(section)
        PutBack(action)
        SaveSoon()
        SaveAtEnd()
        IsUnreadable : bool
    }
    class HostedSave {
        <<application>>
        File : SaveFile
        TryOpen(place) bool
        Close()
    }
    class SaveStore {
        <<application>>
        PlaceCount : int
        Look(place) SavedPlace
        Write(place, file, isLastBroken)
        Delete(place)
    }
    class SaveFolder {
        <<static>>
        Current : string
        Redirect(folder)
    }
    class SaveFile {
        SchemaVersion : int
        Summary : SaveSummary
        Sections : List~SavedPart~
    }

    SessionSave o-- ISaved : has the sections
    SessionSave ..> HostedSave : fills and has written
    HostedSave *-- SaveFile : contains
    HostedSave ..> SaveStore : uses
    SaveStore ..> SaveFolder : asks
```

**Key statements**
- **The files** are `campaign_<place>.json` in the folder `Campaigns` under Unity's `persistentDataPath`, each with a `.bak`, the save before. `SaveStore` is the only class that touches the disk. It builds its names from the number of a place, refuses a place that does not exist, and never looks what else lies there.
- **`persistentDataPath` is shared with `master`,** whose saves `workshop*.json` are the owner's. No code of this branch names, lists or cleans anything in it but its own files.
- **A whole save is there at every moment:** the new one is written to a `.tmp` and flushed, the last one becomes the `.bak`, and then the new one takes its name.
- **Reading:** a last save that is broken gives way to the one before, and the host is told. One with a newer schema does not: whoever played on from the older one would write over it. Then the place is closed.
- **`HostedSave`** is the workshop that this machine hosts, from before the session until after it. `SessionService.HostAsync` opens it with the place that the menu chose. **Without a place nothing is saved:** so it is for a guest, for `-host` and for a test.
- **`SessionSave`** collects. Whoever has something to keep implements `ISaved` and registers it on the host once it is spawned; it gets back at once what was saved of it. All sections are taken in one frame, so a unit is never in two places or in none. A section that is not registered keeps what the file had.
- **What cannot be read:** whatever a `Restore` throws the session catches and logs, and the others get theirs all the same. From then on it writes nothing more (`IsUnreadable`), because the file still has what the game could not read, and tells the host once. So no section has to think of it. Something that is given back later than its section goes through the same guard, `SessionSave.PutBack`: each piece of the floor, and each player who comes back.
- **When:** after the time of the [sheet](../../GDD/06_Balancing/Progression.md#saving); two seconds after `SaveSoon`, which a module calls when something important has happened; and with `SaveAtEnd` as the session begins to end, while its objects still exist (`SaveOnLeave` in Networking). After that nothing is written any more.
- **The disk works on another thread.** Only the taking costs time of a frame.

**What is saved is text that only its owner reads.** Definitions go by their ID and times by the seconds that are left. What the game does not know any more is left out with a warning.

- **`StackSaver`** turns a stack into its save shape and back: item, count, conditions, lump, clock, and what it was made from. `SlotSaver` of Inventory does the same for an inventory, slot by slot.
- **A part of a whole** is an `ISaved` too: a component on the prefab of a piece, which the floor finds and does not know ([_Building_Module › Saving](../Building/_Building_Module.md#saving)). For a thing of the scene that nobody builds, such as the assembly bench, a `SavedObject` beside it makes its parts a section.
- **`ISummarized`** adds what the menu tells of a workshop: gold, reputation, researches.

| Section | Module | What is in it |
| --- | --- | --- |
| `treasury`, `research`, `merchant` | Progression | The two numbers; points by ID, the chosen one, the given weapons; the lots by ID, and the time |
| `backpacks`, `loose`, `players` | Inventory | The step of the larger backpack; what lies loose; what each player has, by their key |
| `floor` | Building | The pieces with their parts: `station` (Processing), `storage` (Interaction, also a leftover tray), `perches` (Transport) |
| `bench` | Core (`SavedObject`) | The assembly bench, by its part `station` |
| `letters` | Orders | The letters, the number of the last one, the time to the next |

**The order of restoring**
1. **As they spawn** the sections that only set values take theirs: treasury, research, backpacks, merchant, letters, and the list of players.
2. **With the first tick** loose stacks, the bench and the floor are put up. When the pieces of the floor are filled: [_Building_Module › Saving](../Building/_Building_Module.md#saving). In which order a station takes its own: [_Processing_Module › Saving](../Processing/_Processing_Module.md#saving).
3. **After the pieces** come the lines ([_Transport_Module › Saving](../Transport/_Transport_Module.md#saving)), and a player whenever they are there ([_Inventory_Module › Data](../Inventory/_Inventory_Module.md#data)).

### Saving Something New

1. **Implement `ISaved`** where the state is: as a section, or as a component on the prefab of a piece. `SaveId` never changes.
2. **Register a section** in `OnHostSpawned` if it only sets values, or with the first host tick if it spawns objects or fills slots; `Unregister` in `OnHostDespawned`. A part of a piece registers nowhere. A test fails for a prefab that holds units and has no part.
3. **`Capture`** gives `null` while it is still being put up. Then nothing at all is saved at that moment.
4. **`Restore`** is called only when something was saved; else the section begins as in a new workshop, and `Register` says so. In `Restore` nothing may begin, be used up or be announced. What it cannot read it may throw.
5. **A new field** needs no new schema, and a missing one has its default. A field whose meaning changes raises `SaveFile.CurrentSchema`, and then needs a step that converts older files.

**Key decisions**
- It is in Core and not in Progression, as on `master`: Inventory and Processing have sections too and may not reference Progression, and saving has no rule of the game in it.
- One contract for sections and for parts: both are asked for text and given it back.
- Sections as text in one file, so that each module changes its shape alone and a file can be read by eye.
- The tests and the bot lead `SaveFolder` into a temporary folder before anything of the game runs (`TemporarySaves`), and it refuses any folder under `persistentDataPath`. So a test cannot forget it.

**Rejected**
- **Saving after milestones only** (`master`): what lies on the floor and in the stations changes all the time.
- **Converting the saves of `master`:** they hold items, conditions and a tree that this branch does not have.
- **A file for each section:** a crash between two of them would leave units twice or nowhere.

---

## Texts

**Key statements**
- `GameTexts` is the one place where player-facing words live. Rules and services hold keys; `Get(key)` gives the text, or the key itself so that a missing entry is visible.
- Keys are grouped by who shows them, with a prefix each. A text with `{0}` is a format string: `lobby.name` takes the host's name. A key that is put together at run time, such as `blocked.<reason>` and `input.<action>`, has an entry for every value.
- A caption that never changes is written into its prefab and has no key.
- It is a static class with a constant table. What replaces the body of `Get` later is an open decision ([Overview §5](../Technical_Overview.md#5-open-technical-decisions)); no caller changes with it.
- Names that an editor script writes are loaded beside the table with `Load`, from text assets of `key=text` lines. These are the names of the items ([Items › Data](../Inventory/Items.md#data)) and of the stations ([_Processing_Module › Data](../Processing/_Processing_Module.md#data)), and the names and texts of the clients ([_Orders_Module › Data](../Orders/_Orders_Module.md#data)). `CoreInstaller` has the list of these assets and loads them before anything is registered.

The third-party `StatesController` answers its localisation calls from `GameTexts` too (`Assets/ThirdParty/README.md`).

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `UserSettingsService.OnChanged` | `Change` has applied and saved | The settings panels and the main menu's name field. The camera reads the look settings every frame |
| `InputBindings.OnChanged` | A button changed, the waiting for one began or ended, or `Refusal` is another one | The controls screen and `ButtonNames` |
| `ButtonNames.OnChanged` | `InputBindings.OnChanged` was raised, or the player took the other device | The interaction prompt and the backpack hint |
| `SessionSave.OnFailed` | The disk did not take a save; the next one tries again | The messages of the host |
| `SessionSave.OnUnreadable` | Once, when something of the saved workshop could not be read. Whoever listens later asks `IsUnreadable` | The messages of the host |
| `Anchor<T>.OnBound`, `OnUnbound` | A shorter-lived container appears or goes ([Dependency_Injection](Dependency_Injection.md#binding-a-port-to-its-implementer)) | `GameUiOpener`, which creates the in-game interface for the local player's character |

---

## Unity C# Reference Code

The contracts of `Assets/_Project/Scripts/Core` that other modules implement or call, as they are built. The containers, the injection bases and `Anchor<T>` are in [Dependency_Injection](Dependency_Injection.md#unity-c-reference-code).

```csharp
// Core/Domain/IHostClock.cs
namespace Armotheca.Core
{
    /// <summary>Host time for rules and timers. Implemented over PurrNet's TickManager.</summary>
    public interface IHostClock
    {
        uint Tick { get; }
        float TickSeconds { get; }
        uint ToTicks(float seconds);
        float ToSeconds(uint ticks);

        /// <summary>Seconds until an absolute tick, never negative.</summary>
        float SecondsUntil(uint tick);

        /// <summary>Seconds since an absolute tick, never negative: a client's clock can be a little behind the host's.</summary>
        float SecondsSince(uint tick);
    }
}
```

```csharp
// Core/Domain/IPlayerBound.cs
namespace Armotheca.Core
{
    /// <summary>
    /// A host-side object that holds something for a player: a work lock, a place at a hold, a membership.
    /// ReleasePlayer must be safe to call for a player who holds nothing here.
    /// </summary>
    public interface IPlayerBound
    {
        void ReleasePlayer(ulong playerId);
    }
}
```

```csharp
// Core/Domain/InputContext.cs
namespace Armotheca.Core
{
    /// <summary>What the player's input is for at a moment. InputService holds a stack of them; compared by identity, so each is one shared instance.</summary>
    public sealed class InputContext
    {
        /// <summary>The character is steered.</summary>
        public static readonly InputContext Gameplay = new("Player", true);

        /// <summary>A screen or a list is open: the pointer is free and the character gets no input.</summary>
        public static readonly InputContext Interface = new("Interface", false);

        /// <summary>The one action map that is on.</summary>
        public string ActionMap { get; }

        /// <summary>The pointer is locked and hidden.</summary>
        public bool LocksPointer { get; }

        public InputContext(string actionMap, bool locksPointer)
        {
            ActionMap = actionMap;
            LocksPointer = locksPointer;
        }
    }
}
```

```csharp
// Core/Domain/BindingSlot.cs
using System.Collections.Generic;
using System.Linq;
using UnityEngine.InputSystem;

namespace Armotheca.Core
{
    /// <summary>One row of the controls screen: an action and where its keyboard/mouse and gamepad bindings are. -1: cannot be changed.</summary>
    public readonly struct BindingSlot
    {
        public readonly InputAction Action;
        public readonly string NameKey;
        public readonly int KeyboardIndex;
        public readonly int GamepadIndex;

        /// <summary>The action of another map that always has the same buttons and no row of its own, or null.</summary>
        public readonly InputAction Follower;

        public BindingSlot(InputAction action, string nameKey, int keyboardIndex, int gamepadIndex, InputAction follower = null)
        {
            Action = action;
            NameKey = nameKey;
            KeyboardIndex = keyboardIndex;
            GamepadIndex = gamepadIndex;
            Follower = follower;
        }

        public int IndexFor(bool gamepad)
        {
            return gamepad ? GamepadIndex : KeyboardIndex;
        }

        /// <summary>The same in the follower. -1 where that has no button of this device, and without a follower.</summary>
        public int FollowerIndexFor(bool gamepad)
        {
            return BindingRules.FindButton(Follower, gamepad);
        }

        /// <summary>The button it has now, or null for one that cannot be changed.</summary>
        public string PathFor(bool gamepad)
        {
            var index = IndexFor(gamepad);
            return index < 0 ? null : Action.bindings[index].effectivePath;
        }

        /// <summary>
        /// The maps its button of this device works in: that of its action, and that of the follower if it has one there too. In each of them a
        /// button does one thing.
        /// </summary>
        public IReadOnlyList<InputActionMap> MapsFor(bool gamepad)
        {
            return FollowerIndexFor(gamepad) < 0 ? new[] { Action.actionMap } : new[] { Action.actionMap, Follower.actionMap };
        }

        public bool SharesMapWith(BindingSlot other, bool gamepad)
        {
            return MapsFor(gamepad).Intersect(other.MapsFor(gamepad)).Any();
        }
    }
}
```

```csharp
// Core/Domain/ISaved.cs
namespace Armotheca.Core
{
    /// <summary>
    /// Something of the workshop that is saved. Either a section, which its owner registers with the SessionSave, or a part of something else that
    /// is saved: a component on the prefab of a piece, or of a SavedObject. Whoever saves the whole knows none of its parts.
    /// </summary>
    public interface ISaved
    {
        /// <summary>Never changes, and no other section has it, or no other part of the same whole.</summary>
        string SaveId { get; }

        /// <summary>
        /// JSON, of this moment. Times are seconds that are left, and everything that has an ID goes by that. A section gives null while it is
        /// still being put up: then nothing of the workshop is saved in this moment.
        /// </summary>
        string Capture();

        /// <summary>
        /// What Capture once gave. Called once, on the host, when everything of it is spawned, and not at all where nothing was saved of it: then it
        /// stays as it has spawned. What the game does not know any more is left out. What cannot be read may throw: then the session is not
        /// saved. Nothing may begin or be used up before all of it is there.
        /// </summary>
        void Restore(string saved);
    }
}
```

```csharp
// Core/Domain/ISummarized.cs
namespace Armotheca.Core
{
    /// <summary>A section of the save that has something to say in the menu, beside ISaved.</summary>
    public interface ISummarized
    {
        void AddTo(SaveSummary summary);
    }
}
```

```csharp
// Core/Domain/IPlayerKeys.cs
namespace Armotheca.Core
{
    /// <summary>
    /// Host: who a player is from one session to the next. The number of a player is that of one session; the key is that of their machine. It is
    /// shown to nobody and sent to nobody.
    /// </summary>
    public interface IPlayerKeys
    {
        /// <summary>
        /// False until the player has said who they are, which can be after their character is there. The key is null for one who is not remembered:
        /// another player of this session has the same, or they have none.
        /// </summary>
        bool TryGet(ulong playerId, out string key);
    }
}
```

The other files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Core/Domain/HostClockExtensions.cs` | `TickIn`: the tick in so many seconds, the counterpart of `SecondsUntil` |
| `Core/Runtime/SaveFolder.cs` | Where the saved workshops lie |
| `Core/Runtime/SaveStore.cs` | The files of the saved workshops: reading, writing, deleting |
| `Core/Runtime/HostedSave.cs` | The saved workshop that this machine hosts now |
| `Core/Runtime/SessionSave.cs` | Host: what is saved of the session, and when |
| `Core/Runtime/SavedObject.cs` | Makes a thing of the scene a section of the save |
| `Core/Runtime/StackSaver.cs`, `Domain/SavedStack.cs`, `SavedItemPart.cs` | A stack as it is saved, and back |
| `Core/Domain/SaveFile.cs`, `SaveSummary.cs`, `SavedPart.cs` | The root of a save, what the menu tells of it, and one section or part |
| `Core/Domain/SavedPlace.cs`, `PlaceState.cs` | What lies in a place, and what can be done with it |
| `Core/Data/SaveSettings.cs` | The type of the asset `Settings_Saves` |
| `DevTools/TemporarySaves.cs` | Leads the saves of a test or the bot into a temporary folder |
| `Core/Domain/BindingRules.cs` | Which bindings a player can change, why a button is refused, and the swap of one that is taken |
| `Core/Domain/BindingRefusal.cs` | The reasons a button is refused |
| `Core/Runtime/InputBindings.cs` | Loads and saves the player's buttons, and waits for a new one |
| `Core/Runtime/ButtonNames.cs` | What a button is called, and which device is in use |
| `Core/Domain/PlayerBindings.cs` | The list of every `IPlayerBound` alive on the host, and the release of a leaving player from all of them |
| `Core/Domain/PlayerName.cs` | `PlayerName.Clean`, the rule for a player's name |
| `Core/Domain/GameTexts.cs` | The player-facing texts and their keys, and the loading of generated names |
| `Core/Runtime/SyncSlots.cs` | A fixed number of replicated values that only the host sets, for any module: opened with the same count on every peer; a change is sent once and raised on every peer ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)) |
| `Core/Runtime/HostClock.cs` | `IHostClock` over PurrNet's tick module |
| `Core/Runtime/InputService.cs` | The copy of the input actions, the stack of contexts, and the pointer |
| `Core/Runtime/UserSettings.cs` | The preferences of one machine, as data with their defaults |
| `Core/Runtime/UserSettingsService.cs` | Loads, applies, changes and saves the `UserSettings` |
| `Core/CoreInstaller.cs` | Registers in the root scope: the `NetworkManager`, the `ItemCatalog`, `SaveSettings`, `SaveStore`, `HostedSave`, `UserSettingsService`, `InputService` over the asset `IA_Player`, `InputBindings`, `ButtonNames`, and the two anchors. Loads the generated names |
| `Core/CoreSessionInstaller.cs` | Registers in the session scope: `HostClock` as `IHostClock`, `PlayerBindings`, `SessionSave` and `StackSaver` |
| `Core/Armotheca.Core.asmdef` | The assembly of the module; references PurrNet, VContainer, UniTask and the Input System |

---

## Testing Notes

- **EditMode (`CoreTests`):** every registered lease is released once, also one that registered twice; names are cleaned.
- **EditMode (`InputTests`):** with nothing pushed no action map is on; a pushed context turns its map on and the others off; the top of the stack decides, and popping in any order leaves the right one on top.
- **EditMode (`BindingTests`):** the slots of the asset `IA_Player` are the rows the design names; a button that another slot has is swapped; a change for the keyboard leaves the gamepad alone.
- **EditMode (`BindingSetTests`):** the rows of a screen are a set of their own, a swap stays inside its set, and an action that follows another one gets its button; the buttons to pause and to go back are refused to every row of their map, the backpack's in both, each refusal has its reason and each reason a text; no two changes put two actions of one map on one button.
- **EditMode (`SyncSlotsTests`),** without a network: every slot has its default after each opening; only a real change is told, and one who hears of it may change the slot again. What a guest gets is in `TwoPlayerInventoryTests`.
- **EditMode (`SaveFolderTests`):** tests save outside of the player's folder and nobody can lead them into it; the names of the files; what a run through all places leaves behind.
- **EditMode (`SaveStoreTests`, `SessionSaveTests`):** a save that breaks off at every step of writing; a broken one, with and without a whole one before; a newer one; sections that nobody asks for; a part that cannot be read, after which the files stay as they are; when it is saved, and that nothing is written that was not restored.
- **EditMode (`StackSaverTests`, `SectionSaveTests`, `FloorSaveTests`):** a unit of every kind, each section and each part go into text and back; a station with a job, a fire and an imp; what the game does not know any more.
- **EditMode (`SaveSpeedTests`):** how long taking a large workshop holds up a frame. It writes the times into the log.
- **PlayMode (`SavedWorkshopTests`):** a workshop that is left and hosted again has everything once; a broken file. **Second process (`TwoPlayerSaveTests`):** a guest who leaves and comes back.
- **EditMode (`ContentTests`):** the asset `IA_Player` holds the maps and actions of [Input](#input), each bound for keyboard and mouse and for a gamepad.
- **PlayMode (`HostClockTests`):** in a hosted session the clock converts at the tick rate of the [Technical Overview](../Technical_Overview.md#2-target-specifications), a duration never rounds down to nothing, the tick advances, and seconds until a past tick are 0.
- **With a second process:** the release of a lease when a client's process is killed is part of `TwoPlayerTests` ([_Interaction_Module › Testing Notes](../Interaction/_Interaction_Module.md#testing-notes)).
- **PlayMode:** a setting that is changed is applied at once (`MenuTests`, the volume slider), and a button changed by a key press shows in the prompt (`ControlsTests`).
- **Not tested:** loading and saving the settings; waiting for a button with a real device; the pointer, which a test must not lock in the Editor.
- **Not repaired:** saved buttons that already break the rule, as a build before the rule could make them or a build of `master` with the backpack on the gamepad's East button. They load as they are; another change of the row or a reset puts them right.

---

## Waits for Later Steps

What `Scripts/Core` holds on `master` and does not hold here. Each comes back with the system that first uses it ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)), in the shape the design then gives it.

- **Ports between later systems:** with the system that asks through them.
- **Drops and elements:** with the first system that rolls a drop or has an element.
- **The port for sounds and effects:** with Feedback.
- **Helpers** for lists of live objects and for distances on the floor: with their first user.
- **Colours that carry meaning:** with the first interface that warns or rates by colour.
- **Further user settings** (music volume, skipping mini-games, colour vision): each with the system it sets.
- **Input actions that nothing reads:** each with the system that reads it, with its ID from `master`.
- **Further texts:** with the system that shows them.

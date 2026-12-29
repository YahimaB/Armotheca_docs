---
id: _Core_Module
type: module
module: Core
namespace: Armotheca.Core
status: Draft
---

# Core Module

> **Design:** technical-only (no GDD system) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [The Host Clock](#the-host-clock) · [Leases](#leases) · [User Settings](#user-settings) · [Texts](#texts) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

What every other module builds on, defined once. Every module may depend on Core; Core depends on no module, only on PurrNet, VContainer and UniTask.

| Part | For | Where |
| --- | --- | --- |
| Containers, installers, injection of networked objects | Every module that registers or needs a service | [Dependency_Injection](Dependency_Injection.md) |
| `IHostClock`, `HostClock` | Every rule and timer that runs on host time | [The Host Clock](#the-host-clock) |
| `IPlayerBound`, `PlayerBindings` | Whatever the host holds for a player, and Networking, which says when a player leaves | [Leases](#leases) |
| `UserSettings`, `UserSettingsService` | The preferences of one machine | [User Settings](#user-settings) |
| `PlayerName` | The settings and the lobby's roster, which both take names from outside | [User Settings](#user-settings) |
| `GameTexts` | Every text a rule names by key | [Texts](#texts) |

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
- `HostClock` implements it over PurrNet's tick module and tick rate. It is the only place that converts.
- It is a session service: it exists while a session's scene is loaded, on every peer. On a client `Tick` is the tick PurrNet has synced from the host.
- Without a running network `Tick` is 0.

**Key decisions**
- Rules must not read `Time.time` ([Gameplay_Architecture §7](../Architectures/Gameplay_Architecture.md#7-inputs-to-rules)), and tuning values are in seconds, so one service has to turn one into the other.
- The interface lies in `Domain/` and holds no PurrNet type, so a rule can be given a fake clock in an EditMode test.

---

## Leases

**Key statements**
- An `IPlayerBound` is a host-side object that holds something for a player: a work lock, a helper slot, a membership.
- `PlayerBindings` is the list of every such object that is alive on the host. It is a session service. An owner that registers twice is still released once.
- A networked component that implements `IPlayerBound` is registered and unregistered by its base class, `AbstractInjectedNetworkBehaviour`, on the host, while it is spawned. It only has to implement the interface.
- **When a player leaves,** `SessionService` raises `OnPlayerLeaving` on the host, while the player's objects still exist. The session's `LeaseReleaser`, in Networking, passes it on to `PlayerBindings.ReleaseAll(playerId)`, which calls `ReleasePlayer` of every owner once.
- `PlayerBindings.Nobody` is the ID no player has.

**Key decisions**
- A disconnect must free everything a player held, and Networking, which notices the disconnect, cannot know the modules that hold things. That every host-side lock is a lease is the rule of [Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle).
- `ReleasePlayer` must be safe for a player who holds nothing there, so the caller needs no list of who holds what.
- `ReleaseAll` walks the list backwards and checks its bounds, because a release may despawn an owner, which unregisters it.

No module has a lease yet: the first comes with the first thing only one player may use at a time.

---

## User Settings

**Key statements**
- `UserSettings` is the data: the player's name, the master volume, fullscreen, VSync, the quality level and the last address joined.
- `UserSettingsService` loads it when it is created, applies it and saves it. It is a root service; `Current` holds the values to read.
- `Change(edit)` is the one way to change a value and keep it: it runs the edit, cleans the name, applies everything, saves and raises `OnChanged`.
- The one exception is `-name` on the command line of a build: it sets the player's name for one run without saving it ([_Networking_Module › Application Flow](../Networking/_Networking_Module.md#application-flow)). A `Change` in the same run saves all values, this name included.
- `Apply` sets the listener volume, the quality level and VSync, and fullscreen outside of the Editor and of batch mode. `AppFlow` calls it once at start.
- A machine without a name gets the default name of `GameTexts` and three random digits. A quality level of -1 means the project's default.
- Settings are local and never replicated. The name reaches other players through the lobby's hello ([_Networking_Module](../Networking/_Networking_Module.md#the-lobby)).

**Key decisions**
- `PlayerPrefs` and not a file: the values are few, and they belong to the machine, not to a save.
- `UserSettings` is a class with public fields, because `JsonUtility` writes those and an edit is a few assignments.

`PlayerName.Clean` is the rule for a name, a static function in `Domain/`. `UserSettingsService` applies it to the player's own name, and `LobbyRoster.TryAdd` to every name the host receives.

---

## Texts

**Key statements**
- `GameTexts` is the one place where player-facing words live. Rules and services hold keys; `Get(key)` gives the text, or the key itself so that a missing entry is visible.
- It holds the default player name, the name of a lobby and the six reasons a session gives (`session.*`). `lobby.name` is a format string: its `{0}` is the host's name.
- It is a static class with a constant table. What replaces the body of `Get` later is an open decision ([Overview §5](../Technical_Overview.md#5-open-technical-decisions)); no caller changes with it.

The third-party `StatesController` answers its localisation calls from `GameTexts` too (`Assets/ThirdParty/README.md`).

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `UserSettingsService.OnChanged` | `Change` has applied and saved | Nothing yet; the settings screen and whatever follows a setting |
| `Anchor<T>.OnBound`, `OnUnbound` | A shorter-lived container appears or goes ([Dependency_Injection](Dependency_Injection.md#binding-a-port-to-its-implementer)) | Nothing yet |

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
    /// A host-side object that holds something for a player: a work lock, a helper slot, a membership.
    /// ReleasePlayer must be safe to call for a player who holds nothing here.
    /// </summary>
    public interface IPlayerBound
    {
        void ReleasePlayer(ulong playerId);
    }
}
```

The other files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Core/Domain/PlayerBindings.cs` | The list of every `IPlayerBound` alive on the host, and the release of a leaving player from all of them |
| `Core/Domain/PlayerName.cs` | `PlayerName.Clean`, the rule for a player's name |
| `Core/Domain/GameTexts.cs` | The player-facing texts and their keys |
| `Core/Runtime/HostClock.cs` | `IHostClock` over PurrNet's tick module |
| `Core/Runtime/UserSettings.cs` | The preferences of one machine, as data with their defaults |
| `Core/Runtime/UserSettingsService.cs` | Loads, applies, changes and saves the `UserSettings` |
| `Core/CoreInstaller.cs` | Registers in the root scope: the `NetworkManager`, `UserSettingsService` and the two anchors |
| `Core/CoreSessionInstaller.cs` | Registers in the session scope: `HostClock` as `IHostClock`, and `PlayerBindings` |
| `Core/Armotheca.Core.asmdef` | The assembly of the module; references PurrNet, VContainer and UniTask |

---

## Testing Notes

- **EditMode (`CoreTests`):** every registered lease is released once, also one that registered twice; names are cleaned.
- **PlayMode (`HostClockTests`):** in a hosted session the clock converts at the tick rate of the [Technical Overview](../Technical_Overview.md#2-target-specifications), a duration never rounds down to nothing, the tick advances, and seconds until a past tick are 0.
- **With a second process:** the release of a lease when a client's process is killed is part of `TwoPlayerTests` ([_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes)).
- **Not tested:** loading, applying and saving the settings; a lease of a real networked component, since none exists.

---

## Waits for Later Steps

What `Scripts/Core` holds on `master` and does not hold here. Each comes back with the system that first uses it ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)), in the shape the design then gives it.

- **Item types:** with Items, as the design then defines them.
- **Ports between later systems:** with the system that asks through them.
- **Drops and elements:** with the first system that rolls a drop or has an element.
- **The port for sounds and effects:** with Feedback.
- **Helpers** for lists of live objects and for distances on the floor: with their first user.
- **Colours that carry meaning:** with the first interface that warns or rates by colour.
- **Further user settings** (music volume, look, key bindings, skipping mini-games, colour vision): each with the system it sets.
- **Further texts:** with the system that shows them.

---
id: Application_Architecture
type: architecture
level: runtime-structure
status: Draft
---

# Application Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Design:** technical-only (no GDD system)

The runtime structure of one running game: how it boots, which scenes and scopes exist at which time, how the application moves between menu and session, and which code runs when. Networked behaviour inside a session is in [Network_Architecture](Network_Architecture.md).

**Contents:** [1. Scene Topology](#1-scene-topology) · [2. Boot Sequence](#2-boot-sequence) · [3. Scopes and Lifetimes](#3-scopes-and-lifetimes) · [4. Application Flow](#4-application-flow) · [5. Async Model](#5-async-model) · [6. Update Model](#6-update-model) · [7. Errors, Logging and Teardown](#7-errors-logging-and-teardown) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

---

## 1. Scene Topology

Scenes are composition units with a lifetime, not levels in a sequence. Names follow [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure).

```mermaid
flowchart TB
    subgraph PERSIST["Persistent object (DontDestroyOnLoad)"]
        ROOT["PF_RootScope<br/>RootScope, NetworkManager, camera, installers,<br/>PF_UI_Root with the menus"]
    end
    BOOT["Boot<br/>entry point only"]
    MENU["MainMenu<br/>empty"]
    subgraph SESSION["Session (loaded by PurrNet)"]
        WS["Workshop<br/>public scene: every player"]
    end
    BOOT --> MENU
    MENU -->|"host starts the game, or a client joins"| WS
    WS -->|leave or host lost| MENU
    PERSIST -.- BOOT
    PERSIST -.- MENU
    PERSIST -.- SESSION
```

| Scene | Loaded by | Mode | Lifetime | Contains |
| --- | --- | --- | --- | --- |
| `Boot` | Unity (build index 0) | Single | Until `MainMenu` is loaded | Nothing; kept empty so startup cost is the root scope |
| `MainMenu` | `AppFlow` | Single | Until a session's scene is loaded | Nothing. The screens are on `PF_UI_Root`, which lives with the root scope ([_UI_Module › Containers](../UI/_UI_Module.md#containers)) |
| `Workshop` | PurrNet `ScenesModule`, **public** | Single | The session | `SessionScope` with the session installers of every module that has one; a floor and a light; the building floor with what stands on it at the start ([_Building_Module](../Building/_Building_Module.md#the-grid)), the assembly bench and the mailbox; the test targets ([_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets)); the test items ([_Inventory_Module › Test Content](../Inventory/_Inventory_Module.md#test-content)); the spawn points of the players with PurrNet's `PlayerSpawner` ([_Movement_Module › The Player Character](../Movement/_Movement_Module.md#the-player-character)) |

Rules:

- **A session's scene is loaded only through PurrNet,** so every peer agrees on scene identity and observers. Calling `SceneManager.LoadSceneAsync` for it is a defect. `AppFlow` loads `MainMenu` itself, because the menu belongs to no session.
- **No scene contains a manager that must outlive it.** Anything that outlives a scene is a service in the root scope.
- **Play in the Editor works from `Boot`, `MainMenu` and `Workshop`.** Started from `Workshop`, the game hosts a session through the normal flow and ends in it. Any other open scene is left alone, which is what the PlayMode tests rely on.

---

## 2. Boot Sequence

There is one entry point. Nothing else is allowed to start work from `Awake` or `Start` before the root scope has been built.

```mermaid
sequenceDiagram
    autonumber
    participant U as Unity runtime
    participant BS as Bootstrap (Core)
    participant VC as VContainer
    participant AF as AppFlow (entry point)
    participant SS as SessionService

    U->>BS: Before the first scene loads
    BS->>VC: Create the root scope from VContainerSettings
    VC->>VC: Run the installers on PF_RootScope, build the container
    VC->>AF: StartAsync(cancellation)
    AF->>AF: Apply the local settings
    alt started in Boot
        AF->>U: Load MainMenu
    else started in the session scene (Editor)
        AF->>U: Load MainMenu
        AF->>SS: HostAsync, then StartGame
    end
    opt a build with command-line arguments
        AF->>SS: host or join, as the arguments say
    end
```

- `Bootstrap` is a static class in Core with `[RuntimeInitializeOnLoadMethod(BeforeSceneLoad)]`. `VContainerSettings` is a preloaded asset of the player and names `PF_RootScope` as its root scope; in the Editor, `Bootstrap` loads it from the preloaded assets itself.
- `AppFlow` is a plain C# class registered as a VContainer entry point (`IAsyncStartable`). It is the only place that sequences application-level steps. How it starts a session without a menu, and the command line of a build: [_Networking_Module › Application Flow](../Networking/_Networking_Module.md#application-flow).

---

## 3. Scopes and Lifetimes

What each scope holds and who sees whom: [Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes). Which scopes exist at which point of the game:

```mermaid
flowchart LR
    M1["Main menu<br/>RootScope, UiScope"] -->|"the session scene loads"| W["Session<br/>+ SessionScope"]
    W -->|"the own character appears"| P["In the game<br/>+ LocalPlayerScope, GameUiScope"]
    P -->|"leave or host lost"| M1
```

- **Session state cannot leak.** Whatever belongs to a session is registered in `SessionScope`, and the scope is disposed with the session scene. The next session gets new instances, so no service needs a reset.
- **Two root services do hold connection state,** because they decide whether a session exists: `SessionService` and `LobbyService`. `SessionService` resets the lobby at the end of its teardown.

---

## 4. Application Flow

There is no "GameManager". The application's state is the state of its session, held by `SessionService` as one `SessionState` value; `AppFlow` reacts to it.

```mermaid
stateDiagram-v2
    [*] --> Offline
    Offline --> Connecting: HostAsync or JoinAsync
    Connecting --> InLobby: in the member list, no game running
    Connecting --> InGame: joined a game that runs
    Connecting --> Leaving: denied, timed out, cancelled
    InLobby --> Loading: host calls StartGame
    InLobby --> InGame: a client's session scene is loaded
    Loading --> InGame: the session scene is loaded
    InLobby --> Leaving: leave or host lost
    Loading --> Leaving: leave or host lost
    InGame --> Leaving: leave or host lost
    Leaving --> Offline: network stopped, lobby reset
```

What each state means and what ends it: [_Networking_Module › Application Flow](../Networking/_Networking_Module.md#application-flow).

- **Failure is a result, not an exception.** Whoever hosts or joins gets `null` or the text key of the reason. Every wait is bounded by a timeout.
- **The way back is one event.** However a session ends, and also when hosting or joining fails, `SessionService` raises `OnSessionEnded`, and `AppFlow` returns to `MainMenu`. No other code loads the menu.
- **Quit leaves first.** The application does not close while a session runs: the session is left, then the game quits.
- **Where a player is inside a session is not an application state.** It is session state, owned by the systems that move players.

---

## 5. Async Model

UniTask is the only asynchronous mechanism ([Overview §1](../Technical_Overview.md#1-technology-stack-decided)).

| Rule | Reason |
| --- | --- |
| Game state is touched on the main thread only | Unity API and the simulation are single-threaded |
| No coroutines, no `System.Threading.Tasks.Task` in game code | One model. Why UniTask: [Overview §1](../Technical_Overview.md#why-these-choices-summary) |
| No `async void`. Event handlers use `async UniTaskVoid` and are started with `.Forget()` | An exception in `async void` cannot be observed |
| An `async` method that can be abandoned takes a `CancellationToken` as its last parameter | Operations stop when their owner dies |
| Network waits (host, join, shutdown) are bounded with a timeout | A lost packet or a peer that left must not hang a flow |
| Gameplay durations use network ticks, not `UniTask.Delay` | A delay is local time; rules run on host ticks ([Network_Architecture §6](Network_Architecture.md#6-time-and-determinism)) |
| `await` never sits between validating an intent and mutating state | State may change during the await and invalidate the check; re-validate after any await on the host |

`UniTask.Delay` remains fine for presentation and for waiting on the engine (`NetworkConnection` waits three frames for PurrNet to clear its modules).

---

## 6. Update Model

Two clocks run in each process: the render frame (variable, target 60 Hz) and the network tick (fixed 30 Hz). Who is allowed to run code on which:

| Clock | API | Used for |
| --- | --- | --- |
| Network tick, host | PurrNet's `onTick`, which calls `HostTick(tick)` on components derived from `AbstractInjectedNetworkBehaviour` between `StartHostTick` and `StopHostTick`; time is read through `IHostClock` | Authoritative simulation |
| Frame | `Update` | Input sampling, local movement, cosmetic prediction |
| Late frame | `LateUpdate` | Camera, view follow |
| Service tick | VContainer `ITickable` | Plain C# services that need a frame callback: `LanLobbyProvider` answers lobby queries on it |

- **Authoritative logic is tick-driven**; its cost does not rise with frame rate and it behaves the same at 40 FPS and 144 FPS.
- **Presentation never runs on the tick** and simulation never runs in `LateUpdate`.
- **Nothing polls for changes in `Update`**; it subscribes to the event. Polling wastes frames and hides latency. The one exception is a value that has no event, read behind a comparison with what is shown ([_UI_Module › Rules](../UI/_UI_Module.md#rules)).
- **Order between systems is explicit**: a system that must run after another is called by it or subscribed to its event. Script Execution Order is fragile global configuration and is not used to fix ordering bugs.

---

## 7. Errors, Logging and Teardown

- **Validation failures are not exceptions.** A rejected intent is a normal result (`bool`, a result enum, a text key). Exceptions are for programmer errors and broken invariants.
- **Assertions** (`Debug.Assert`) guard invariants in development builds and are stripped from release: an [`Anchor<T>`](../Core/Dependency_Injection.md#binding-a-port-to-its-implementer) asserts that it is not bound twice.
- **Logging** is `Debug.Log` and `Debug.LogError`. What is logged is for developers; what a player reads comes from `GameTexts`.
- **Teardown is symmetric with setup.** Whatever subscribes in `Start` or `OnEnable` unsubscribes in `Dispose` or `OnDisable`; whatever a networked component starts on spawn it stops on despawn, because pooled objects spawn again.

---

## Testing Notes

- **§4:** `LobbyTests` go from the menu into a session and back ([_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes), which also lists what is checked by hand and what is not tested).
- **§3:** `ContainerTests` check that a session leaves nothing behind ([Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes)).

---

## Waits for Later Steps

- **Realm scenes:** with Exploration.
- **The art scene on top of the workshop, and the lab scenes,** in both of which a session can start on `master`: with the systems they show.
- **Mob AI as a time-sliced clock in §6:** with the mobs.

---

## Open Technical Questions

- A logging wrapper with a category per module and a compile-time switch is described on `master` and was never built. Decide when the first module logs in a hot path.
- Whether loading gets a screen of its own between `Loading` and `InGame`. Today the lobby screen stays open and says that the workshop loads.

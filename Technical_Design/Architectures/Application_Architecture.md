---
id: Application_Architecture
type: architecture
level: runtime-structure
status: Draft
---

# Application Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Design:** [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md) · [_UI_Flow](../../GDD/05_UI/_UI_Flow.md)

The runtime structure of one running game: how it boots, which scenes and scopes exist at which time, the application state machine, and which code runs when. Networked behaviour inside a session is in [Network_Architecture](Network_Architecture.md).

**Contents:** [1. Scene Topology](#1-scene-topology) · [2. Boot Sequence](#2-boot-sequence) · [3. Scopes and Lifetimes](#3-scopes-and-lifetimes) · [4. Application State Machine](#4-application-state-machine) · [5. Async Model](#5-async-model) · [6. Update Model](#6-update-model) · [7. Errors, Logging and Teardown](#7-errors-logging-and-teardown) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

---

## 1. Scene Topology

Scenes are composition units with a lifetime, not levels in a sequence. Names follow [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure).

```mermaid
flowchart TB
    subgraph PERSIST["Persistent objects (DontDestroyOnLoad)"]
        ROOT["RootScope prefab<br/>application services, UiScope"]
        NM["NetworkManager prefab<br/>PurrNet, transport"]
    end
    BOOT["Boot<br/>entry point only"]
    MENU["MainMenu<br/>menu and lobby screens"]
    subgraph SESSION["Session (loaded by PurrNet)"]
        WS["Workshop<br/>public scene: every player"]
        WA["Workshop_Art<br/>public scene, additive: art on top"]
        R1["Realm instance 1<br/>private scene"]
        R2["Realm instance 2<br/>private scene"]
    end
    BOOT --> MENU
    MENU -->|host or join| WS
    WS -.- WA
    WS -->|door opens| R1
    WS -->|door opens| R2
    WS -->|leave or host lost| MENU
    PERSIST -.- BOOT
    PERSIST -.- MENU
    PERSIST -.- SESSION
```

| Scene | Loaded by | Mode | Lifetime | Contains |
| --- | --- | --- | --- | --- |
| `Boot` | Unity (build index 0) | Single | Until `MainMenu` is loaded | Nothing but the entry point trigger; kept empty so startup cost is the root scope |
| `MainMenu` | Application flow | Single | Until a session starts | Menu, lobby, settings screens |
| `Workshop` | PurrNet `ScenesModule`, **public** | Single | The session | `SessionScope`, stations, doors, mailbox, session managers (`OrderManager`, `ShopProgressionManager`) |
| `Workshop_Art` | PurrNet `ScenesModule`, **public**, queued behind `Workshop` | Additive | The session | Hand-made art on top of the generated `Workshop`: meshes, lights, colliders of props, `GreyboxCover`, `AtmosphereDressing`. No scope, no networked objects. Optional: without it in the build list the workshop stays greybox |
| `Realm_<Name>` | PurrNet `ScenesModule`, **private**, additive | Additive | One expedition ([Realm_Loading](../Exploration/Realm_Loading.md)) | Realm layout, `RealmScope`, spawned nodes and mobs |
| `Sandbox/<Person>/*` | Developer | — | — | Never referenced by the game |

Rules:

- **Gameplay scenes are loaded only through PurrNet** during a session, so every peer agrees on scene identity and observers. Calling `SceneManager.LoadSceneAsync` for a gameplay scene is a defect.
- **Art for a generated scene lives in its own scene** (`<Scene>_Art`), loaded additively behind it, so Rebuild Greybox cannot erase it. `GreyboxCover` stops drawing the greybox shapes the art replaces. What reaches beyond the place, such as a global volume, is listed in `AtmosphereDressing` and is active only while the location's atmosphere is.
- **No scene contains a manager that must outlive it.** Anything that outlives a scene is a service in the root scope.
- **Play in the Editor works from `Boot`, `MainMenu`, `Workshop` and `Workshop_Art`.** Started from `Workshop` or its art scene, the game hosts a session through the normal flow, so iteration does not depend on walking through the menu. A realm scene reports an error: a realm needs a session and a door.

---

## 2. Boot Sequence

There is one entry point. Nothing else is allowed to start work from `Awake` or `Start` before the root scope has been built.

```mermaid
sequenceDiagram
    autonumber
    participant U as Unity runtime
    participant VC as VContainer
    participant AF as AppFlow (entry point)
    participant SV as Root services
    participant ST as Steam
    participant UI as UI

    U->>VC: Before first scene: create RootScope prefab
    VC->>VC: Run module installers, build container
    VC->>AF: StartAsync(cancellation)
    AF->>SV: Load local settings (input, audio, accessibility)
    AF->>SV: Build definition catalog, validate
    AF->>ST: Initialise Steam API
    ST-->>AF: Ready, or unavailable
    AF->>UI: Load MainMenu, show screen
    Note over AF,UI: Steam unavailable: menu shows the error,<br/>local UDP session stays possible in development
```

- `AppFlow` is a plain C# class registered as a VContainer entry point (`IAsyncStartable`). It is the only place that sequences application-level steps.
- Boot is fail-fast: a missing registration, an invalid definition or a duplicate ID stops startup with a readable error in development builds, instead of surfacing later as a `NullReferenceException` in a realm.

---

## 3. Scopes and Lifetimes

What each scope holds and who sees whom: [Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes). Which scopes exist at which point of the game:

```mermaid
flowchart LR
    M1["Main menu<br/>RootScope, UiScope"] -->|"workshop loads"| W["Session<br/>+ SessionScope"]
    W -->|"own character spawns"| P["Playing<br/>+ LocalPlayerScope, GameUiScope"]
    P -->|"a door opens"| R["Expedition<br/>+ RealmScope"]
    R -->|"realm unloads"| P
    P -->|"leave or host lost"| M1
```

- **Session state cannot leak.** Whatever belongs to a session is registered in `SessionScope` or below, and the scope is disposed with the Workshop scene. The next session gets new instances, so no service needs a reset.
- **Two root services do hold connection state,** because they decide whether a session exists: `SessionService` and `LobbyService`. `SessionService` resets both at the end of its teardown.
- **An interaction has no scope.** A swing in progress, a continuous interaction or a mini-game round is a plain object owned by a component, from the start of the action until it ends or is cancelled.

---

## 4. Application State Machine

The top-level flow is an explicit finite state machine with asynchronous transitions (State pattern). It replaces the usual "GameManager" singleton: it owns no game rules and is not globally accessible; it is driven by UI intents and session events.

```mermaid
stateDiagram-v2
    [*] --> Boot
    Boot --> MainMenu: services ready
    MainMenu --> Hosting: host
    MainMenu --> Joining: join lobby or accept invite
    Hosting --> InSession: workshop loaded, save applied
    Joining --> InSession: workshop loaded, state received
    Hosting --> MainMenu: failed
    Joining --> MainMenu: failed, timed out, version mismatch
    InSession --> Leaving: leave, host lost, kicked
    Leaving --> MainMenu: session torn down
    MainMenu --> [*]: quit
    InSession --> [*]: quit
```

| State | Entry work | Exit condition |
| --- | --- | --- |
| `Boot` | §2 | Services ready |
| `MainMenu` | Show menu; listen for Steam invites | Host or join requested |
| `Hosting` | Create Steam lobby, start PurrNet host, load `Workshop` as public scene, load save and apply it to session managers | Workshop ready, or failure |
| `Joining` | Join lobby, check build and catalog version ([Network_Architecture §7](Network_Architecture.md#7-session-lifecycle)), start PurrNet client, wait for scene and initial state | Workshop ready, or failure / timeout |
| `InSession` | `SessionScope` exists; enable gameplay input | Leave requested, connection lost |
| `Leaving` | Save (host), stop PurrNet, leave lobby, unload session scenes (disposes `SessionScope`) | Teardown complete |

- **Each state is a class** with `EnterAsync(CancellationToken)` and `ExitAsync()`. A transition cancels the token of the state being left, so a half-finished join cannot complete after the player pressed "Cancel".
- **Transitions are serialized.** A request arriving during a transition is queued or rejected; two transitions never interleave.
- **Player location is not an application state.** Being in the workshop or in a realm differs per player and is session state owned by doors ([Door_Instances](../Exploration/Door_Instances.md)). `InSession` covers both.
- **Failure is a transition, not an exception path.** Every network wait has a timeout and ends in `MainMenu` with a reason the UI can show.

---

## 5. Async Model

UniTask is the only asynchronous mechanism ([Overview §1](../Technical_Overview.md#1-technology-stack-decided)).

| Rule | Reason |
| --- | --- |
| Game state is touched on the main thread only | Unity API and the simulation are single-threaded |
| No coroutines, no `System.Threading.Tasks.Task` in game code | One model; coroutines cannot return values or be cancelled cleanly, `Task` allocates |
| No `async void`. Event handlers use `async UniTaskVoid` and are started with `.Forget()` | An exception in `async void` cannot be observed |
| Every `async` method takes a `CancellationToken` as its last parameter and passes it to every await | Operations stop when their owner dies |
| Token source by owner: `destroyCancellationToken` for a behaviour, the state's token in `AppFlow`, the scope's token for realm work | Lifetime of the operation equals lifetime of the owner |
| Network waits (join, awaitable RPC, scene load) are bounded with a timeout | A lost packet or a peer that left must not hang a flow |
| `OperationCanceledException` is expected and not logged as an error | Cancellation is normal control flow |
| Unobserved exceptions are routed through `UniTaskScheduler.UnobservedTaskException` to the logger | No silent failure |
| Gameplay durations use network ticks, not `UniTask.Delay` | A delay is local time; rules run on host ticks ([Network_Architecture §6](Network_Architecture.md#6-time-and-determinism)) |
| `await` never sits between validating an intent and mutating state | State may change during the await and invalidate the check; re-validate after any await on the host |
| Thread pool (`UniTask.RunOnThreadPool`) only for pure CPU or file work on data copied beforehand; switch back before touching Unity objects | Unity API is main-thread only |

`UniTask.Delay` and tweens remain fine for presentation (fades, menu transitions).

---

## 6. Update Model

Two clocks run in each process: the render frame (variable, target 60 Hz) and the network tick (fixed 30 Hz). Who is allowed to run code on which:

| Clock | API | Used for |
| --- | --- | --- |
| Network tick, host | PurrNet `TickManager` (`onTick`), which calls `HostTick(tick)` on host components that have work; time is read through `IHostClock` | Authoritative simulation: station progress, door timers, pressure, ritual phases, continuous interaction |
| AI tick, host | Each realm's `HordeSystem` and `MobDirector`, time-sliced on top of the network tick | Mob decisions ([Horde](../Exploration/Horde.md), [Mob_AI](../Exploration/Mob_AI.md)) |
| Frame | `Update` | Owner movement, input sampling, cosmetic prediction |
| Late frame | `LateUpdate` | Camera, view follow, interpolation-dependent visuals |
| Service tick | VContainer `ITickable` | Plain C# services that need a frame callback (no hidden `MonoBehaviour` runner objects) |

```mermaid
flowchart TB
    subgraph FRAME["Every frame"]
        direction TB
        F1["Input sampling<br/>owner only"]
        F2["Owner movement, cosmetic prediction<br/>Update"]
        F3["Interpolation of remote objects<br/>PurrNet"]
        F4["Animation"]
        F5["Camera, view follow<br/>LateUpdate"]
        F6["UI: only what changed"]
        F7["Culling and rendering<br/>URP"]
        F1 --> F2 --> F3 --> F4 --> F5 --> F6 --> F7
    end
    subgraph TICK["Every network tick: 30 Hz"]
        direction TB
        T1["Receive: intents on host, state on clients"]
        T2["Host simulation<br/>stations, doors, pressure, interactions"]
        T3["AI slice<br/>one third of each realm's mobs per tick"]
        T4["Send: changed state only"]
        T1 --> T2 --> T3 --> T4
    end
    TICK -. "state and events" .-> FRAME
    FRAME -. "intents" .-> TICK
```

- **Authoritative logic is tick-driven**; its cost does not rise with frame rate and it behaves the same at 40 FPS and 144 FPS.
- **Feel is frame-driven**: owner movement, camera and interpolation run every frame so the game is smooth above the tick rate.
- **Presentation never runs on the tick** and simulation never runs in `LateUpdate`.
- **Nothing polls for changes in `Update`**; it subscribes to the event. Polling wastes frames and hides latency.
- **Order between systems is explicit**: a system that must run after another is called by it or subscribed to its event. Script Execution Order is fragile global configuration and is not used to fix ordering bugs.

---

## 7. Errors, Logging and Teardown

- **Validation failures are not exceptions.** A rejected intent is a normal result (`bool`, result enum, or denial RPC). Exceptions are for programmer errors and broken invariants.
- **Assertions** (`Debug.Assert`) guard invariants in development builds and are stripped from release.
- **Logging** goes through one thin Core wrapper with a category per module and a compile-time switch, so verbose logs cost nothing in release builds and never allocate in hot paths.
- **Teardown is symmetric with setup.** Whatever subscribes in `OnSpawned` / `OnEnable` / `Initialize` unsubscribes in `OnDespawned` / `OnDisable` / `Dispose`. Pooled networked objects are reused, so a missed unsubscribe becomes a duplicated callback on the next spawn.
- **Quit** from `InSession` runs the `Leaving` work first and is bounded by a timeout so the process always exits.

---

## Testing Notes

- **EditMode:** `AppFlow` with fake services: every transition in §4, including failure and cancel during `Joining`; transitions are serialized.
- **PlayMode:** boot to `MainMenu` with no errors and no missing registrations; host → leave → host again gives new session services and leaves every anchor unbound in the menu; open and close a realm twice and assert no object or subscription from the first instance remains.
- **Editor:** entering Play Mode from `Workshop` reaches a playable host session; from a realm scene it reports the error of §1.

---

## Open Technical Questions

- Loading screen ownership between `AppFlow` and UI for `Hosting` / `Joining` (the realm load is hidden by the door animation, [Realm_Loading](../Exploration/Realm_Loading.md)).

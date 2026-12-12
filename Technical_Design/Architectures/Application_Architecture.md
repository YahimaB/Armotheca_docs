---
id: Application_Architecture
type: architecture
level: runtime-structure
status: Draft
---

# Application Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Design:** [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md) · [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Related:** [Dependency_Injection](../Core/Dependency_Injection.md) · [_Networking_Module](../Networking/_Networking_Module.md) · [Realm_Loading](../Exploration/Realm_Loading.md)

The runtime structure of one running game: how it boots, which scenes and scopes exist at which time, the application state machine, and the rules for asynchronous code. Networked behaviour inside a session is in [Network_Architecture](Network_Architecture.md).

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
        R1["Realm instance 1<br/>private scene"]
        R2["Realm instance 2<br/>private scene"]
    end
    BOOT --> MENU
    MENU -->|host or join| WS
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
| `Realm_<Name>` | PurrNet `ScenesModule`, **private**, additive | Additive | One expedition ([Realm_Loading](../Exploration/Realm_Loading.md)) | Realm layout, `RealmScope`, spawned nodes and mobs |
| `Sandbox/<Person>/*` | Developer | — | — | Never referenced by the game |

Rules:

- **Gameplay scenes are loaded only through PurrNet** during a session, so every peer agrees on scene identity and observers. Calling `SceneManager.LoadSceneAsync` for a gameplay scene is a defect.
- **No scene contains a manager that must outlive it.** Anything that outlives a scene is a service in the root scope.
- **Any gameplay scene can be started directly in the Editor.** A small editor bootstrap starts a host and loads the open scene through the normal flow, so iteration does not depend on walking through the menu and no scene has "works only when entered from Boot" wiring.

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

The six scopes, their content and who sees whom are in [Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes). This section is about when they exist.

| Lifetime | Holder | Created | Destroyed | Examples |
| --- | --- | --- | --- | --- |
| Application | `RootScope`, `UiScope` | Before the first scene | Process exit | Network manager, session service, settings, input, playback, save file; menus and navigation |
| Session | `SessionScope` on the root of `Workshop` | Workshop scene loads | Workshop scene unloads: leave, host lost | Order book, shop progression, door states, leases, host clock, `RealmInstanceService` |
| Realm instance | `RealmScope` on the root of the realm scene | Door opens | Expedition ends | Realm layout and state, `MobDirector`, nodes, mobs, drops |
| Own character | `LocalPlayerScope` and `GameUiScope` under it | This peer becomes the owner of its character | The character is gone | Character parts, current place, music choice, HUD and game screens |
| Interaction | Plain objects owned by a component | Action starts | Action ends or is cancelled | A swing in progress, a continuous interaction, a mini-game round |

```mermaid
flowchart LR
    M1["Main menu<br/>RootScope, UiScope"] -->|"workshop loads"| W["Session<br/>+ SessionScope"]
    W -->|"own character spawns"| P["Playing<br/>+ LocalPlayerScope, GameUiScope"]
    P -->|"a door opens"| R["Expedition<br/>+ RealmScope"]
    R -->|"realm unloads"| P
    P -->|"leave or host lost"| M1
```

**Session state cannot leak.** Whatever belongs to a session is registered in `SessionScope` or below, and the scope is disposed with the Workshop scene. The next session gets new instances, so no service needs a reset. Rules:

1. A service that would have to clear itself between sessions belongs in `SessionScope`.
2. Two root services do hold connection state, because they decide whether a session exists: `SessionService` and `LobbyService`. `SessionService` resets both at the end of its teardown.
3. A longer-lived service reaches into a shorter scope only through an [`Anchor<T>`](Module_Architecture.md#binding-a-port-to-its-implementer), which is empty while that scope does not exist.
4. A PlayMode test plays, leaves and plays again, and asserts that the scopes are gone and the services are new.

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
    InSession --> [*]: quit (host saves first)
```

| State | Entry work | Exit condition |
| --- | --- | --- |
| `Boot` | §2 | Services ready |
| `MainMenu` | Show menu; listen for Steam invites | Host or join requested |
| `Hosting` | Create Steam lobby, start PurrNet host, load `Workshop` as public scene, load save and apply it to session managers | Workshop ready, or failure |
| `Joining` | Join lobby, check build and catalog version ([Network_Architecture §7](Network_Architecture.md#7-session-lifecycle)), start PurrNet client, wait for scene and initial state | Workshop ready, or failure / timeout |
| `InSession` | `SessionScope` exists; enable gameplay input | Leave requested, connection lost |
| `Leaving` | Host: save. Stop PurrNet, leave lobby, unload session scenes (disposes `SessionScope`) | Teardown complete |

- **Each state is a class** with `EnterAsync(CancellationToken)` and `ExitAsync()`. A transition cancels the token of the state being left, so a half-finished join cannot complete after the player pressed "Cancel".
- **Transitions are serialized.** A request arriving during a transition is queued or rejected; two transitions never interleave.
- **Player location is not an application state.** Being in the workshop or in a realm differs per player and is session state owned by doors ([Door_Instances](../Exploration/Door_Instances.md)). `InSession` covers both.
- **Failure is a transition, not an exception path.** Every network wait has a timeout and ends in `MainMenu` with a reason the UI can show.

---

## 5. Realm Instance Lifetime

A realm scene and its `RealmScope` live exactly as long as the expedition. The network side of entering a realm is in [Network_Architecture §5](Network_Architecture.md#5-interest-management).

```mermaid
stateDiagram-v2
    [*] --> Loading: door opens (host)
    Loading --> Populating: scene loaded, RealmScope built
    Populating --> Active: nodes and mobs spawned from realm seed
    Active --> Active: players enter and leave
    Active --> Unloading: expedition ends
    Unloading --> [*]: objects despawned, RealmScope disposed, scene unloaded
```

- Ownership is hierarchical: the door owns the `RealmInstance`, the instance owns its director and spawned objects, the scope owns its disposables. Unloading walks that tree in reverse; nothing registers itself globally, so nothing is forgotten.
- A client that never enters a realm never loads it. A client that leaves a realm unloads it when the host removes it from the scene.
- Anything created for a realm (pools, lookups, subscriptions to root services) is registered with the `RealmScope` as a disposable, or it will outlive the realm.

---

## 6. Async Model

UniTask is the only asynchronous mechanism ([Overview §1](../Technical_Overview.md#1-technology-stack-decided)).

| Rule | Reason |
| --- | --- |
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

## 7. Update Model

Who is allowed to run code each frame or tick.

| Clock | API | Used for |
| --- | --- | --- |
| Network tick, host | PurrNet `TickManager` (`onTick`), which calls `HostTick(tick)` on host components that have work; time is read through `IHostClock` | Authoritative simulation: station progress, door timers, pressure, ritual phases, continuous interaction |
| AI tick, host | Each realm's `MobDirector`, time-sliced on top of the network tick | Mob decisions ([Mob_AI](../Exploration/Mob_AI.md)) |
| Frame | `Update` | Owner movement, input sampling, cosmetic prediction |
| Late frame | `LateUpdate` | Camera, view follow, interpolation-dependent visuals |
| Service tick | VContainer `ITickable` | Plain C# services that need a frame callback (no hidden `MonoBehaviour` runner objects) |

- A component with nothing to do disables itself instead of early-returning from `Update` every frame (a resource node updates only while being harvested, [Resource_Nodes](../Exploration/Resource_Nodes.md)).
- Order between systems is explicit: a system that must run after another is called by it or subscribed to its event. Script Execution Order is not used to fix ordering bugs.

Budgets and the frame pipeline: [Performance_Architecture](Performance_Architecture.md).

---

## 8. Errors, Logging and Teardown

- **Validation failures are not exceptions.** A rejected intent is a normal result (`bool`, result enum, or denial RPC). Exceptions are for programmer errors and broken invariants.
- **Assertions** (`Debug.Assert`) guard invariants in development builds and are stripped from release.
- **Logging** goes through one thin Core wrapper with a category per module and a compile-time switch, so verbose logs cost nothing in release builds and never allocate in hot paths.
- **Teardown is symmetric with setup.** Whatever subscribes in `OnSpawned` / `OnEnable` / `Initialize` unsubscribes in `OnDespawned` / `OnDisable` / `Dispose`. Pooled networked objects are reused, so a missed unsubscribe becomes a duplicated callback on the next spawn.
- **Quit** from `InSession` runs the `Leaving` work first (the host saves) and is bounded by a timeout so the process always exits.

---

## Testing Notes

- **EditMode:** `AppFlow` with fake services: every transition in §4, including failure and cancel during `Joining`; transitions are serialized.
- **PlayMode:** boot to `MainMenu` with no errors and no missing registrations; host → leave → host again gives new session services and leaves every anchor unbound in the menu; open and close a realm twice and assert no object or subscription from the first instance remains.
- **Editor:** entering Play Mode from `Workshop` or a realm scene reaches a playable host session.

---

## Open Technical Questions

- Loading screen ownership between `AppFlow` and UI for `Hosting` / `Joining` (the realm load is hidden by the door animation, [Realm_Loading](../Exploration/Realm_Loading.md)).

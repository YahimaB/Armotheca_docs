# Armotheca - Technical Overview

> Technical counterpart of the [Vision](../GDD/00_Overview/Vision.md). Technical docs are organised by code module; see [_Module_Map](_Module_Map.md).

## 1. Technology Stack (Decided)

| Area | Decision | Notes |
|---|---|---|
| **Engine** | **Unity 6.3 LTS** (latest 6000.3.x patch) | Supported until December 2027. Planned single upgrade to 6.7 LTS mid-production (see §6). |
| **Architecture** | **GameObjects + MonoBehaviours, no ECS** | Data/runtime split with ScriptableObjects and plain C# domain logic (§3). Jobs + Burst allowed for isolated hot spots. |
| **Networking** | **FishNet (Fish-Networking) 4.x** | Player-hosted: one player runs server and client in the same process (FishNet host mode). |
| **Transport** | **FishySteamworks** on **Steamworks.NET** | Steam peer-to-peer through Steam's relay; host IP is never revealed. Steam lobbies for invites and joining. |
| **Async** | **UniTask (Cysharp) 2.x** | Allocation-free `async`/`await` on the player loop for scene loading, timed sequences and awaiting network events. Used instead of coroutines and `System.Threading.Tasks.Task`; cancel with `destroyCancellationToken`. |
| **Dependency injection** | **VContainer 1.x** | Root scope for app and session services, one child scope per realm scene. Networked objects are injected in `OnStartNetwork`; networked state is never injected. See [Dependency_Injection](Core/Dependency_Injection.md). |
| **Rendering** | **URP** (Universal Render Pipeline 17.x) | Standard Lit shader, metallic workflow; stylization comes from painted textures and lighting, not a toon shader. |
| **UI** | **uGUI only** (+ TextMeshPro) | Screen Space canvases for menus/HUD, World Space canvases for diegetic UI. UI Toolkit is not used. |
| **Input** | Unity Input System | Action maps for keyboard/mouse and gamepad; full remapping. |
| **Platforms** | PC (Steam): Windows; Steam Deck (Linux/Proton) | FishySteamworks supports Windows, macOS, Linux. |

### Why these choices (summary)
- **No ECS:** At 1–4 players, ≤20 mobs and ~40 nodes per realm there is no performance need. Unity Entities is mid-transition ("ECS for all", CoreCLR) and would force Netcode for Entities; LeoECS Proto has a very small community and no networking integration.
- **FishNet:** Free, actively maintained, mature host mode, built-in client prediction and lag compensation available if combat needs them later, and a first-class Steam transport.
- **UniTask:** Zero-allocation struct tasks that run on Unity's player loop (main thread, respects pause and `timeScale`), awaitable `AsyncOperation`s and cancellation tied to object lifetime. Coroutines can't return values or be cancelled cleanly; `Task` allocates and isn't player-loop aware. Free (MIT) and widely used.
- **VContainer:** Actively maintained, fast with low allocations, parent/child scopes that match the persistent-scene + additive-realm layout, and built-in UniTask integration. Zenject/Extenject was rejected: reflection-heavy, extra IL2CPP stripping setup, barely maintained, and its signals overlap with our C# events.
- **uGUI only:** Proven world-space canvases for the game's heavily diegetic UI, Animator/particle support, built-in gamepad navigation; one UI system for the whole team.
- **Unity 6.3 LTS:** Current LTS with the longest runway; FishNet supports Unity 6 LTS. 6.0 LTS ends support in October 2026; 6.7 is still in beta.

---

## 2. Target Specifications

- **Target Framerate:** Solid 60 FPS on mid-tier hardware (GTX 1660 / Ryzen 5 3600) and on Steam Deck.
- **Scene budgets** (for level art and lighting):

  |                     | Desktop (1080p)                      | Steam Deck |
  | ------------------- | ------------------------------------ | ---------- |
  | Visible triangles   | ≤ 1,500,000                          | ≤ 800,000  |
  | Draw calls          | ≤ 1,000                              | ≤ 600      |
  | Materials per frame | Keep low via trim sheets and atlases |            |

- **Session:** 1–4 players, one of them hosting. Drop-in / drop-out through Steam lobbies.
- **Network tick:** FishNet `TimeManager` tick rate 30 Hz (initial value; raise if combat feel requires it).
- **Physics & Interaction:** Kinematic character controller with overlap-based interaction and snap-to-socket placement.
- **Data Architecture:** ScriptableObject-driven definitions (materials, weapons, mobs, realms, doors, orders) with plain C# runtime models that are serializable and unit-testable.

---

## 3. Architecture Principles

- **Data / Runtime split:** ScriptableObjects (`*Definition`) hold static design data. Runtime state lives in plain C# classes or structs that can be sent over the network as IDs + small values.
- **Host authority for game state:** The host (FishNet server side) owns orders, station state, node/mob health, door state and progression. Clients send intents via `[ServerRpc]` and receive results via `SyncVar<T>` / `SyncList<T>` / `[ObserversRpc]`.
- **Owner authority for movement:** Each client simulates its own character for responsiveness (FishNet `NetworkTransform` with client authority); the host validates and relays (see [_Movement_Module](Movement/_Movement_Module.md)).
- **Events over polling:** Systems expose C# events (`OnX`) consumed by UI, audio and VFX, keeping presentation decoupled.
- **Injected services, not singletons:** Behaviours get local services (session, save, audio, input, realm loading) through VContainer `[Inject]` fields, never static singletons or `FindObjectOfType`. Plain C# logic takes constructor arguments and does not know the container. See [Dependency_Injection](Core/Dependency_Injection.md).
- **Small, testable domain logic:** Rules such as weapon assembly, order validation and quality tiers are pure functions with no `MonoBehaviour` or networking dependency. Switching the network layer would not touch them.
- **Reference code convention:** Code samples in the technical docs are written as plain `MonoBehaviour`s for readability. In production, networked components derive from FishNet's `NetworkBehaviour`, server-only logic is guarded with `IsServerInitialized` / `[Server]`, and the "host RPCs" described in each doc are `[ServerRpc]` methods.

---

## 4. Networking Setup (FishNet + FishySteamworks)

Player-hosted FishNet host mode over FishySteamworks (Steam relay, Steam lobbies), additive realm scenes with scene observer conditions, tick-based server time, no prediction initially. Full setup and the Phase 1 networking spike: [_Networking_Module](Networking/_Networking_Module.md).

---

## 5. Shared Types (`Armotheca.Core`)

Types used by several modules (`ElementType`, `DropEntry`, `DropRoller`) live in [_Core_Module](Core/_Core_Module.md), along with the dependency-injection base `InjectedNetworkBehaviour` ([Dependency_Injection](Core/Dependency_Injection.md)).

---

## 6. Engine Upgrade Plan

| When | Version | Condition |
|---|---|---|
| Start of production | Unity 6.3 LTS | — |
| After the Phase 2 multiplayer milestone | Unity 6.7 LTS | Only once 6.7 LTS is released and FishNet/FishySteamworks list it as supported. Needed because 6.3 support ends December 2027, close to launch. |
| Not before launch | Unity 6.8+ (CoreCLR) | FishNet relies on Unity's IL post-processing for code generation; wait for explicit FishNet support. |

---

## 7. Code Organization

One module = one `Armotheca.<Module>` namespace = one assembly (`Scripts/<Module>/`) = one folder in `Technical_Design/`, named like its GDD system. The full map of modules, namespaces and the GDD docs they implement is [_Module_Map](_Module_Map.md).

---

## 8. Open Technical Decisions

| Decision | Options | Notes |
|---|---|---|
| Realm loading | Additive scenes at offsets vs separate physics scenes | See [Realm_Loading](Exploration/Realm_Loading.md). |
| Save format | JSON vs binary | Progression persistence, see [_Progression_Module](Progression/_Progression_Module.md). |
| Host migration | None (session ends if host leaves) vs custom migration | Default: session ends and players return to the main menu; progression is saved on the host's machine. |

---

## 9. Documentation Standards (Technical Docs)

Templates and rules for module and topic docs are in the `docs-technical-design` skill (`.claude/skills/docs-technical-design/`): every module states its scope (traced to GDD IDs), data (traced to balancing sheets), networking, events, reference code and tests.

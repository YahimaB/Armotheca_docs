# Armotheca - Technical Overview

> Technical counterpart of the [Vision](../GDD/00_Overview/Vision.md). Technical docs are organised by code module; see [_Module_Map](_Module_Map.md). The architecture across modules, level by level, is in [_Architecture_Map](Architectures/_Architecture_Map.md).

## 1. Technology Stack (Decided)

| Area | Decision | Notes |
|---|---|---|
| **Engine** | **Unity 6.3 LTS** (latest 6000.3.x patch) | Supported until December 2027. Planned single upgrade to 6.7 LTS mid-production (see §6). |
| **Architecture** | **GameObjects + MonoBehaviours, no ECS** | Data/runtime split with ScriptableObjects and plain C# domain logic (§3). Jobs + Burst allowed for isolated hot spots. |
| **Networking** | **PurrNet 1.x** (pinned to a stable release) | Player-hosted: one player runs server and client in the same process (PurrNet host mode). Network Rules preset **ServerStrict**: only the host spawns, despawns and assigns ownership. |
| **Transport** | **PurrNet `SteamTransport`** on **Steamworks.NET** | Steam peer-to-peer through Steam's relay; host IP is never revealed. Steam lobbies for invites and joining. `UDPTransport` for local tests. |
| **Async** | **UniTask (Cysharp) 2.x** | Allocation-free `async`/`await` on the player loop for scene loading, timed sequences and awaiting network events. Used instead of coroutines and `System.Threading.Tasks.Task`; cancel with `destroyCancellationToken`. |
| **Dependency injection** | **VContainer 1.x** | Six scopes that follow lifetime: application, UI, session, realm, local player, in-game UI. Networked objects are injected in `OnEarlySpawn`; objects spawned at runtime are never registered. See [Dependency_Injection](Core/Dependency_Injection.md). |
| **Rendering** | **URP** (Universal Render Pipeline 17.x) | Standard Lit shader, metallic workflow; stylization comes from painted textures and lighting, not a toon shader. |
| **UI** | **uGUI only** (+ TextMeshPro) | Screen Space canvases for menus/HUD, World Space canvases for diegetic UI. UI Toolkit is not used. |
| **Input** | Unity Input System | Action maps for keyboard/mouse and gamepad; full remapping. |
| **Platforms** | PC (Steam): Windows; Steam Deck (Linux/Proton) | PurrNet's Steam transport supports Windows, macOS, Linux. |

### Why these choices (summary)
- **No ECS:** At 1–4 players, ≤20 mobs and ~40 nodes per realm there is no performance need. Unity Entities is mid-transition ("ECS for all", CoreCLR) and would force Netcode for Entities; LeoECS Proto has a very small community and no networking integration.
- **PurrNet:** MIT licensed with every feature free (lag compensation via collider rollback, client-side prediction, network LOD, delta compression). Built-in reconnection (cookie identity, so a returning player gets their own state back), Steam transport included, private per-player scenes with separate physics for realm instances, awaitable RPCs that fit UniTask, and host migration under active development. **Risk:** PurrNet is younger (launched 2024) and releases fast; pin a stable tag, read the changelog before every upgrade, and keep game rules free of PurrNet types (§3) so the network layer stays replaceable.
- **UniTask:** Zero-allocation struct tasks that run on Unity's player loop (main thread, respects pause and `timeScale`), awaitable `AsyncOperation`s and cancellation tied to object lifetime. Coroutines can't return values or be cancelled cleanly; `Task` allocates and isn't player-loop aware. Free (MIT) and widely used.
- **VContainer:** Actively maintained, fast with low allocations, parent/child scopes that match the application → session → realm lifetimes, and built-in UniTask integration. Zenject/Extenject was rejected: reflection-heavy, extra IL2CPP stripping setup, barely maintained, and its signals overlap with our C# events.
- **uGUI only:** Proven world-space canvases for the game's heavily diegetic UI, Animator/particle support, built-in gamepad navigation; one UI system for the whole team.
- **Unity 6.3 LTS:** Current LTS with the longest runway; PurrNet supports Unity 2022.3 and newer, including 6.3. 6.0 LTS ends support in October 2026; 6.7 is still in beta.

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
- **Network tick:** PurrNet `TickManager` tick rate 30 Hz (initial value; raise if combat feel requires it).
- **Physics & Interaction:** Kinematic character controller with overlap-based interaction and snap-to-socket placement.
- **Data Architecture:** ScriptableObject-driven definitions (materials, weapons, mobs, realms, doors, orders) with plain C# runtime models that are serializable and unit-testable.

---

## 3. Architecture Principles

- **Data / Runtime split:** ScriptableObjects (`*Definition`) hold static design data. Runtime state lives in plain C# classes or structs that can be sent over the network as IDs + small values.
- **Host authority for game state:** The host (PurrNet server side) owns orders, station state, node/mob health, door state and progression. Clients send intents via `[ServerRpc]` and receive results via `SyncVar<T>` / `SyncList<T>` / `[ObserversRpc]`.
- **Owner authority for movement:** Each client simulates its own character for responsiveness (PurrNet `NetworkTransform` with owner authority); the host validates and relays (see [_Movement_Module](Movement/_Movement_Module.md)).
- **Events over polling:** Systems expose C# events (`OnX`) consumed by UI, audio and VFX, keeping presentation decoupled.
- **Injected services, not singletons:** Behaviours get local services (session, save, audio, input, realm loading) through VContainer `[Inject]` fields, never static singletons or `FindObjectOfType`. Plain C# logic takes constructor arguments and does not know the container. See [Dependency_Injection](Core/Dependency_Injection.md).
- **Small, testable domain logic:** Rules such as weapon assembly, order validation and quality tiers are pure functions with no `MonoBehaviour` or networking dependency. Switching the network layer would not touch them.
- **Architecture documents:** How these principles are applied across modules (layers, dependency rules, network pipeline, data, presentation, performance) is described in [Architectures/](Architectures/_Architecture_Map.md). Additions those documents make beyond this overview are listed there as [Proposed Decisions](Architectures/_Architecture_Map.md#proposed-decisions).
- **Reference code convention:** Code samples in the technical docs are written as plain `MonoBehaviour`s for readability. In production, networked components derive from PurrNet's `NetworkBehaviour` (through `AbstractInjectedNetworkBehaviour` when they need services), server-only logic is guarded with `isServer` / `[ServerOnly]`, players are identified by `PlayerID`, and the "host RPCs" described in each doc are `[ServerRpc]` methods.

---

## 4. Networking Setup (PurrNet + Steam)

Player-hosted PurrNet host mode over PurrNet's `SteamTransport` (Steam relay, Steam lobbies), realm scenes loaded as private PurrNet scenes that only their players load and observe, tick-based server time, no prediction initially. Full setup and the Phase 1 networking spike: [_Networking_Module](Networking/_Networking_Module.md).

---

## 5. Shared Types (`Armotheca.Core`)

Types used by several modules (`ElementType`, `DropEntry`, `DropRoller`) live in [_Core_Module](Core/_Core_Module.md), along with the dependency-injection base `AbstractInjectedNetworkBehaviour` ([Dependency_Injection](Core/Dependency_Injection.md)).

---

## 6. Engine Upgrade Plan

| When | Version | Condition |
|---|---|---|
| Start of production | Unity 6.3 LTS | — |
| After the Phase 2 multiplayer milestone | Unity 6.7 LTS | Only once 6.7 LTS is released and PurrNet lists it as supported. Needed because 6.3 support ends December 2027, close to launch. |
| Not before launch | Unity 6.8+ (CoreCLR) | PurrNet relies on Unity's IL post-processing for code generation; wait for explicit PurrNet support. |

---

## 7. Code Organization

One module = one `Armotheca.<Module>` namespace = one assembly (`Scripts/<Module>/`) = one folder in `Technical_Design/`, named like its GDD system. The full map of modules, namespaces and the GDD docs they implement is [_Module_Map](_Module_Map.md).

---

## 8. Open Technical Decisions

| Decision | Options | Notes |
|---|---|---|
| Realm loading | Additive scenes authored at fixed offsets vs offsets applied at runtime vs separate physics scenes (`PurrSceneSettings.physicsMode`) | [Realm_Loading](Exploration/Realm_Loading.md#architecture--implementation-approaches) selects authored fixed offsets; confirm in the Phase 1 spike. |
| Save format | JSON vs binary | The build uses JSON: one file on the host with a section per module, written to a temporary file first, with one backup. See [_Progression_Module](Progression/_Progression_Module.md). |
| Host migration | None (session ends if host leaves) vs PurrNet host migration | Default: session ends and players return to the main menu; progression is saved on the host's machine. PurrNet's host migration is still maturing (1.26 betas) and its support over the Steam transport is unverified; revisit once it is in a stable release. |

---

## 9. Documentation Standards (Technical Docs)

Templates and rules for module and topic docs are in the `docs-technical-design` skill (`.claude/skills/docs-technical-design/`): every module states its scope (traced to GDD IDs), data (traced to balancing sheets), networking, events, reference code and tests.

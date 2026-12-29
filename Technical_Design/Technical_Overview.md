# Armotheca - Technical Overview

> Technical counterpart of the [Vision](../GDD/00_Overview/Vision.md). Technical docs are organised by code module; see [_Module_Map](_Module_Map.md). The architecture across modules, level by level, is in [_Architecture_Map](Architectures/_Architecture_Map.md).

## 1. Technology Stack (Decided)

| Area | Decision | Notes |
|---|---|---|
| **Engine** | **Unity 6.3 LTS** (latest 6000.3.x patch) | Supported until December 2027. Planned single upgrade to 6.7 LTS mid-production (§4). |
| **Architecture** | **GameObjects + MonoBehaviours, no ECS** | Data/runtime split with ScriptableObjects and plain C# domain logic (§3). Jobs + Burst allowed for isolated hot spots. |
| **Networking** | **PurrNet 1.x** (pinned to a stable release) | Player-hosted: one player runs server and client in the same process (PurrNet host mode). Setup: [_Networking_Module](Networking/_Networking_Module.md). |
| **Transport** | **PurrNet `SteamTransport`** on **Steamworks.NET** | Steam peer-to-peer through Steam's relay; host IP is never revealed. Steam lobbies for invites and joining. `UDPTransport` for local tests. |
| **Async** | **UniTask (Cysharp) 2.x** | Scene loading, timed sequences and awaiting network events. Used instead of coroutines and `System.Threading.Tasks.Task`. |
| **Dependency injection** | **VContainer 1.x** | Scopes and rules: [Dependency_Injection](Core/Dependency_Injection.md). |
| **Save format** | **JSON** | One file on the host's machine ([Data_Architecture §6](Architectures/Data_Architecture.md#6-persistence)). |
| **Rendering** | **URP** (Universal Render Pipeline 17.x) | Standard Lit shader, metallic workflow. The look is soft stylised ([Style §2](../Art_Direction/00_Basics/Style.md#2-target-look)): clean PBR materials and physically based light on simple sculpted shapes; no toon shader, no outlines. |
| **UI** | **uGUI only** (+ TextMeshPro) | Screen Space canvases for menus/HUD, World Space canvases for diegetic UI. UI Toolkit is not used. |
| **Input** | Unity Input System | Action maps for keyboard/mouse and gamepad; full remapping. |
| **Platforms** | PC (Steam): Windows; Steam Deck (Linux/Proton) | PurrNet's Steam transport supports Windows, macOS, Linux. |

### Why these choices (summary)
- **No ECS:** At 1–4 players the only thing that comes in numbers is the horde, up to the alive cap of [Realm Pressure](../GDD/06_Balancing/Exploration.md#realm-pressure) per realm. One system holds it as plain data ([Horde](Exploration/Horde.md)), which gives most of what ECS would without changing the stack. Unity Entities is mid-transition ("ECS for all", CoreCLR) and would force Netcode for Entities; LeoECS Proto has a very small community and no networking integration.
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

---

## 3. Architecture Principles

- **Data / Runtime split:** ScriptableObjects (`*Definition`) hold static design data. Runtime state lives in plain C# classes or structs that can be sent over the network as IDs + small values.
- **Host authority for game state:** The host (PurrNet server side) owns every inventory, orders, station state, node/mob health, door state and progression. Clients send intents via `[ServerRpc]` and receive results via `SyncVar<T>` / `SyncList<T>` / `[ObserversRpc]`.
- **Owner authority for movement:** Each client simulates its own character for responsiveness (PurrNet `NetworkTransform` with owner authority); the host validates and relays (see [_Movement_Module](Movement/_Movement_Module.md)).
- **Content from one table:** Stations, materials, recipes, modifiers and researches are rows of one C# table, expanded into assets, prefabs and test scenes by the greybox generator ([Tech_Tree_Data](Processing/Tech_Tree_Data.md)).
- **Events over polling:** Systems expose C# events (`OnX`) consumed by UI, audio and VFX, keeping presentation decoupled.
- **Injected services, not singletons:** Behaviours get local services (session, save, audio, input, realm loading) through VContainer `[Inject]` fields, never static singletons or `FindObjectOfType`. Plain C# logic takes constructor arguments and does not know the container.
- **Small, testable domain logic:** Rules such as recipes, modifier compilation, weapon assembly and order validation are pure functions with no `MonoBehaviour` or networking dependency. Switching the network layer would not touch them.
- **Reference code convention:** Code samples in the technical docs are written as plain `MonoBehaviour`s for readability. In production, networked components derive from PurrNet's `NetworkBehaviour` (through `AbstractInjectedNetworkBehaviour` when they need services), server-only logic is guarded with `isServer` / `[ServerOnly]`, players are identified by `PlayerID`, and the "host RPCs" described in each doc are `[ServerRpc]` methods.

---

## 4. Engine Upgrade Plan

| When | Version | Condition |
|---|---|---|
| Start of production | Unity 6.3 LTS | — |
| After the Phase 2 multiplayer milestone | Unity 6.7 LTS | Only once 6.7 LTS is released and PurrNet lists it as supported. Needed because 6.3 support ends December 2027, close to launch. |
| Not before launch | Unity 6.8+ (CoreCLR) | PurrNet relies on Unity's IL post-processing for code generation; wait for explicit PurrNet support. |

---

## 5. Open Technical Decisions

| Decision | Options | Notes |
|---|---|---|
| Realm loading | Additive scenes authored at fixed offsets vs offsets applied at runtime vs separate physics scenes (`PurrSceneSettings.physicsMode`) | [Realm_Loading](Exploration/Realm_Loading.md#architecture--implementation-approaches) selects authored fixed offsets; confirm in the Phase 1 spike. |
| Host migration | None (session ends if host leaves) vs PurrNet host migration | Default: session ends and players return to the main menu; progression is saved on the host's machine. PurrNet's host migration is still maturing (1.26 betas) and its support over the Steam transport is unverified; revisit once it is in a stable release. |
| Cost of the target look | Per platform (Desktop, Deck): real-time vs baked shadows for the main light; volumetric haze vs height fog or fog cards; bloom on or off; texture size of World-tier surfaces | The budgets in §2 and the baked lighting in [Performance_Architecture §5](Architectures/Performance_Architecture.md#5-loading-and-rendering-structure) were set before the look asked for soft shadows, bounced light, haze and moderate bloom ([Style §2](../Art_Direction/00_Basics/Style.md#2-target-look), [Colour and Light §4](../Art_Direction/00_Basics/Colour_and_Light.md#4-light)). Measure one finished scene, the workshop hall, on both targets before fixing these settings; the budgets stay as they are until then. |

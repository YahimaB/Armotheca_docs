# Armotheca - Technical Overview

> Technical counterpart of the [Vision](../GDD/00_Overview/Vision.md). Technical docs are organised by code module; see [_Module_Map](_Module_Map.md). The architecture across modules, level by level, is in [_Architecture_Map](Architectures/_Architecture_Map.md).

**On the `rebuild` branch** this document describes the stack and the two modules that are back, Core and Networking ([Rebuild_Plan](../Development_Phases/Rebuild_Plan.md)). What a later system brings is listed in [Waits for Later Steps](#6-waits-for-later-steps).

## 1. Technology Stack (Decided)

| Area | Decision | Notes |
|---|---|---|
| **Engine** | **Unity 6.3 LTS** (latest 6000.3.x patch) | Supported until December 2027. Planned single upgrade to 6.7 LTS mid-production (§4). |
| **Architecture** | **GameObjects + MonoBehaviours, no ECS** | Data/runtime split with ScriptableObjects and plain C# domain logic (§3). Jobs + Burst allowed for isolated hot spots. |
| **Networking** | **PurrNet 1.x** (pinned to a stable release) | Player-hosted: one player runs server and client in the same process. Setup: [_Networking_Module](Networking/_Networking_Module.md). |
| **Transport** | **PurrNet `UDPTransport`** today; **`SteamTransport`** on Steamworks.NET is the decision for release | The build has the UDP transport and a lobby search on the local network. Steam peer-to-peer through Steam's relay and Steam lobbies are not built ([_Networking_Module › Not Built](Networking/_Networking_Module.md#not-built)). |
| **Async** | **UniTask (Cysharp) 2.x** | Scene loading, timed sequences and awaiting network events. Used instead of coroutines and `System.Threading.Tasks.Task`. |
| **Dependency injection** | **VContainer 1.x** | Scopes and rules: [Dependency_Injection](Core/Dependency_Injection.md). |
| **Save format** | **JSON** | One file on the host's machine. No save exists in the build yet ([Data_Architecture §6](Architectures/Data_Architecture.md#6-persistence)). |
| **Rendering** | **URP** (Universal Render Pipeline 17.x) | Standard Lit shader, metallic workflow. The look is soft stylised ([Style §2](../Art_Direction/00_Basics/Style.md#2-target-look)): clean PBR materials and physically based light on simple sculpted shapes; no toon shader, no outlines. |
| **UI** | **uGUI only** (+ TextMeshPro) | Screen Space canvases for menus/HUD, World Space canvases for diegetic UI. UI Toolkit is not used. |
| **Input** | Unity Input System | Action maps for keyboard/mouse and gamepad; full remapping. |
| **Platforms** | PC (Steam): Windows; Steam Deck (Linux/Proton) | PurrNet's Steam transport supports Windows, macOS, Linux. |

### Why these choices (summary)
- **No ECS:** At 1–4 players nothing in the game comes in numbers that GameObjects cannot hold. Unity Entities is mid-transition ("ECS for all", CoreCLR) and would force Netcode for Entities; LeoECS Proto has a very small community and no networking integration.
- **PurrNet:** MIT licensed with every feature free (lag compensation via collider rollback, client-side prediction, network LOD, delta compression). Built-in reconnection (cookie identity), Steam transport included, private per-player scenes with separate physics, awaitable RPCs that fit UniTask, and host migration under active development. **Risk:** PurrNet is younger (launched 2024) and releases fast; pin a stable tag, read the changelog before every upgrade, and keep game rules free of PurrNet types (§3) so the network layer stays replaceable.
- **UniTask:** Zero-allocation struct tasks that run on Unity's player loop (main thread, respects pause and `timeScale`), awaitable `AsyncOperation`s and cancellation tied to object lifetime. Coroutines can't return values or be cancelled cleanly; `Task` allocates and isn't player-loop aware. Free (MIT) and widely used.
- **VContainer:** Actively maintained, fast with low allocations, parent/child scopes that match the application → session lifetimes, and built-in UniTask integration. Zenject/Extenject was rejected: reflection-heavy, extra IL2CPP stripping setup, barely maintained, and its signals overlap with our C# events.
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

- **Session:** 1–4 players, one of them hosting. A player may join a game that already runs.
- **Network tick:** PurrNet `TickManager` tick rate 30 Hz (initial value; raise if combat feel requires it).

---

## 3. Architecture Principles

- **Data / Runtime split:** ScriptableObjects (`*Definition`, `*Settings`) hold static design data. Runtime state lives in plain C# classes or structs that can be sent over the network as IDs + small values.
- **Host authority for game state:** The host (PurrNet server side) owns all game state. Clients send intents via `[ServerRpc]` and receive results via `SyncVar<T>` / `SyncList<T>` / `[ObserversRpc]`.
- **Events over polling:** Systems expose C# events (`OnX`) consumed by UI, audio and VFX, keeping presentation decoupled.
- **Injected services, not singletons:** Behaviours and services get what they need through VContainer `[Inject]` fields, never static singletons or `FindObjectOfType`. Plain C# rules take their inputs as arguments and do not know the container.
- **Small, testable domain logic:** Rules are plain C# with no `MonoBehaviour` or networking dependency, as `LobbyRoster` is. Switching the network layer would not touch them.
- **Reference code is the build.** A listing in a technical doc is a file of the game project, whole. A module doc lists only the contracts other modules code against and names every other file in a table; the full source is in the game repository. What counts as a contract, and how the listings are kept equal to the files: rule 5 of the [docs-technical-design skill](../.claude/skills/docs-technical-design/SKILL.md#rules).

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
| Host migration | None (session ends if host leaves) vs PurrNet host migration | Default: session ends and players return to the main menu. PurrNet's host migration is still maturing (1.26 betas) and its support over the Steam transport is unverified; revisit once it is in a stable release. |
| Cost of the target look | Per platform (Desktop, Deck): real-time vs baked shadows for the main light; volumetric haze vs height fog or fog cards; bloom on or off; texture size of World-tier surfaces | The budgets in §2 were set before the look asked for soft shadows, bounced light, haze and moderate bloom ([Style §2](../Art_Direction/00_Basics/Style.md#2-target-look), [Colour and Light §4](../Art_Direction/00_Basics/Colour_and_Light.md#4-light)). Measure one finished scene on both targets before fixing these settings; the budgets stay as they are until then. |
| Prediction and lag compensation | None vs PurrNet's client-side prediction (PurrDiction) and collider rollback | Neither is used; both are free in PurrNet. Revisit when a latency test, up to the round-trip time of [Network_Architecture §8](Architectures/Network_Architecture.md#8-wire-format-and-budgets), makes timing feel unfair to remote players. |
| Localisation | A localisation package vs a string table of our own | Not in the stack. Until it is decided, rules hold text keys, never display text, and `GameTexts` is the one place that resolves them ([_Core_Module › Texts](Core/_Core_Module.md#texts)), so either can be put behind it without touching a rule. |
| Telemetry of PurrNet | Keep it in release builds vs strip it with the define `PURRNET_NO_TELEMETRY` | PurrNet sends anonymous usage data: installation ID, versions, OS, transport, player count. It is skipped in batch mode and CI. Decide before release. |

---

## 6. Waits for Later Steps

Each line is a part of this document on `master` that speaks of a system which is not back. It returns with that system. What another technical doc waits for is listed there.

- **The content table** from which stations, materials, recipes, modifiers and researches are generated: with the first of them.
- **Realm loading** as an open decision: with Exploration.
- **The horde** as a reason against ECS (one system can hold its mobs as plain data without changing the stack): with the horde.

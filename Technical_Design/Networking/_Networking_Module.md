---
id: _Networking_Module
type: module
module: Networking
namespace: Armotheca.Networking
status: Draft
---

# Networking Module

> **Design:** [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Roadmap:** [Networking-First Principle](../../Development_Phases/Development_Roadmap.md#networking-first-principle)

## Scope

Session, lobby and transport bootstrap: hosting, joining through Steam lobbies, disconnect / rejoin and the PurrNet setup every other module builds on. Each gameplay module documents its own authority and replication in its Networking section.

| GDD doc | Implemented in |
| --- | --- |
| [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md) | [Setup](#setup) |

---

## Setup

- **Package:** PurrNet, pinned to a stable tag in `Packages/manifest.json` (currently `v1.25.0`). Upgrades are deliberate: read `CHANGELOG.md`, upgrade on a branch, rerun the spike checks below. Beta tags and the `dev` branch are not used.
- **Topology:** Host mode. The hosting player calls `NetworkManager.StartHost()`; other players join as clients (`StartClient()`) through a Steam lobby.
- **Network Rules:** the `NetworkManager` uses the **ServerStrict** preset: only the host spawns and despawns (a host-side `Instantiate` / `Destroy` of a networked prefab is a spawn / despawn), gives ownership and changes parents. Client-convenient presets (`Unsafe*`) are not used.
- **Transport:** PurrNet's `SteamTransport` (Steam peer-to-peer through Steam's relay). It compiles only when **Steamworks.NET** (2024 or newer) is installed. During development use Steam's test App ID 480 until Armotheca has its own App ID. `UDPTransport` (or `LocalTransport`) for local tests, switchable from a `Settings_Network` asset.
- **Lobbies:** Steam lobbies carry invites and the member list only; game traffic goes through the transport. Use Steamworks.NET's lobby API directly or PurrNet's Lobby System add-on with its Steam provider (separate download; decide in Week 3).
- **Scenes:** PurrNet's `ScenesModule` loads the workshop as a **public** scene for everyone. Each realm instance is loaded additively as a **private** scene (`PurrSceneSettings { isPublic = false }`); the host adds and removes players with `AddPlayerToScene` / `RemovePlayerFromScene`, and only those players load the scene and observe its objects (see [Realm_Loading](../Exploration/Realm_Loading.md)).
- **Time:** Server time comes from PurrNet's `TickManager` (30 Hz, `syncedTick`); timestamps in door, order and pressure logic use ticks instead of `Time.timeAsDouble`.
- **Rejoin:** PurrNet cookies give a returning player the same identity, so objects they owned stay theirs and `OnOwnerReconnected` fires. What happens to a leaving player's objects (character, held items) is set by the rules' `despawnIfOwnerDisconnects`; see Open Technical Questions.
- **Prediction / lag compensation:** Not used initially (co-op PvE, owner-authoritative movement). Both are free in PurrNet (PurrDiction for prediction, the collider rollback module for lag compensation) if playtests show combat timing problems under latency.
- **Telemetry:** PurrNet sends anonymous usage telemetry (installation ID, versions, OS, transport, player count, Steam App ID); it is skipped in batch mode and CI. Decide before release whether to add the `PURRNET_NO_TELEMETRY` define to strip it from builds.
- **Testing:** Unity Multiplayer Play Mode or a second build for local multiplayer testing (PurrNet gives editor clones their own cookies); `NetworkSimulation` for latency and packet loss; Steam relay tests with two Steam accounts.

### Phase 1 Spike (must pass before committing further)
1. Host a session on Unity 6.3 LTS with the pinned PurrNet release and `SteamTransport`; join through a Steam lobby; disconnect and rejoin, and confirm the rejoining player gets their own identity back.
2. Load a realm as a private scene for one player while another stays in the workshop; confirm the workshop player neither loads the realm nor receives its traffic. Load the same realm scene twice (two doors) and confirm the instances stay separate.
3. Measure round-trip time and bandwidth with 4 players over Steam relay.

---

## Architecture & Implementation Approaches

### Approach A: Callers use PurrNet and Steamworks directly

**Key statements**
- Menu and gameplay code call `NetworkManager.StartHost()` / `StartClient()` where they need them.
- Lobby code calls the Steam lobby API (or the PurrNet Lobby System add-on) directly.
- `Settings_Network` selects the transport.

**Pros**
- No extra code.
- Full access to every SDK feature.

**Cons**
- PurrNet and Steamworks types spread into UI and application flow.
- The open lobby choice (Steamworks.NET API or PurrNet add-on) is visible to every caller.
- Hosting, joining and leaving cannot be tested without Steam.
- Timeout and failure handling is repeated at each call site.

### Approach B: Session facade with a lobby provider

**Key statements**
- `ISessionService` is the only entry point for hosting, joining and leaving: `HostAsync`, `JoinAsync`, `LeaveAsync`, the current state, `OnPlayerJoined`, `OnPlayerLeaving`, `OnPlayerLeft`, `OnSessionEnded`.
- The interface is declared in Core; the implementation lives in `Armotheca.Networking` and is registered by its installer.
- `ILobbyProvider` hides where lobbies come from: Steam (either API), or none for local `UDPTransport` tests.
- Transport selection stays in `Settings_Network`; the facade applies it.
- The facade owns timeouts, the build and catalog version check, and the player-left signal other modules rely on.
- When a player leaves, the host-side facade raises `OnPlayerLeaving` and then `OnPlayerLeft`. `LeaseReleaser`, a service of `SessionScope`, calls `PlayerBindings.ReleaseAll(playerId)` ([Core](../Core/_Core_Module.md#shared-types)) on the first, so subscribers of the second never see a lock still held by that player.

**Pros**
- One place for failure, timeout and cancellation handling.
- The lobby decision is confined to one class.
- The host / join / leave flow is testable with a fake service.
- No other module references Steamworks.NET.

**Cons**
- A thin layer to maintain over two SDKs.
- SDK features must be surfaced deliberately.
- The facade can grow into a general "network manager" if gameplay calls are added to it.

### Selected: Approach B

**Key decisions**
- Steam and PurrNet must stay edge concerns so the network library can be upgraded or replaced ([Network_Architecture §9](../Architectures/Network_Architecture.md#9-network-boundary)).
- The lobby implementation is still undecided (Week 3) and must not block or leak into other work.
- The application flow needs awaitable, cancellable host / join / leave with one failure path ([Application_Architecture §4](../Architectures/Application_Architecture.md#4-application-state-machine)).
- Disconnect handling in every module needs one authoritative player-left signal ([Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle)).
- The facade exposes session operations only; gameplay keeps using PurrNet inside its own `NetworkBehaviour`s.

---

## Open Technical Questions

- Host migration: see [Technical Overview › Open Technical Decisions](../Technical_Overview.md#8-open-technical-decisions).
- Disconnect mid-session: keep a leaving player's character and held items in the world until they rejoin, or despawn them and drop held items (needs a GDD rule in [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md)).
- Telemetry: keep PurrNet's anonymous telemetry in release builds or strip it with `PURRNET_NO_TELEMETRY`.

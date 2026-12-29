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

- **Package:** PurrNet, pinned to a stable tag in `Packages/manifest.json` (currently `v1.25.0`). Upgrades are deliberate: read `CHANGELOG.md`, upgrade on a branch, rerun the [spike checklist](../../Development_Phases/Phase_1_Core_Loop.md#spike-checklist). Beta tags and the `dev` branch are not used.
- **Topology:** Host mode. The hosting player calls `NetworkManager.StartHost()`; other players join as clients (`StartClient()`) through a Steam lobby.
- **Network Rules:** the `NetworkManager` uses the **ServerStrict** preset: only the host spawns and despawns (a host-side `Instantiate` / `Destroy` of a networked prefab is a spawn / despawn), gives ownership and changes parents. Client-convenient presets (`Unsafe*`) are not used.
- **Transport:** PurrNet's `SteamTransport` (Steam peer-to-peer through Steam's relay). It compiles only when **Steamworks.NET** (2024 or newer) is installed. During development use Steam's test App ID 480 until Armotheca has its own App ID. `UDPTransport` (or `LocalTransport`) for local tests, switchable from a `Settings_Network` asset.
- **Lobbies:** Steam lobbies carry invites and the member list only; game traffic goes through the transport. Use Steamworks.NET's lobby API directly or PurrNet's Lobby System add-on with its Steam provider (separate download; decide in Week 3).
- **Time:** Server time comes from PurrNet's `TickManager` (`syncedTick`); how it is used: [Network_Architecture §6](../Architectures/Network_Architecture.md#6-time-and-determinism).
- **Rejoin:** PurrNet cookies give a returning player the same identity (`OnOwnerReconnected` fires), so they are still a member of a running expedition. They get a new character with an empty backpack and empty weapon slots: the old one despawned when they left (`despawnIfOwnerDisconnects`).
- **Leaving:** before the character of a leaving player despawns, the host calls `PlayerInventory.DropAll(withWeapons: true)`, so the backpack and the weapon slots lie on the floor where the player stood ([_Inventory_Module › Networking](../Inventory/_Inventory_Module.md#networking), [M_Inventory_Player › Losing Items](../../GDD/02_Systems/Inventory/M_Inventory_Player.md#losing-items)).
- **Prediction / lag compensation:** Not used initially (co-op PvE, owner-authoritative movement). Both are free in PurrNet (PurrDiction for prediction, the collider rollback module for lag compensation) if playtests show combat, movement or roll timing problems under latency.
- **Telemetry:** PurrNet sends anonymous usage telemetry (installation ID, versions, OS, transport, player count, Steam App ID); it is skipped in batch mode and CI. Decide before release whether to add the `PURRNET_NO_TELEMETRY` define to strip it from builds.
- **Testing:** Unity Multiplayer Play Mode or a second build for local multiplayer testing (PurrNet gives editor clones their own cookies); `NetworkSimulation` for latency and packet loss; Steam relay tests with two Steam accounts. **Armotheca › Build › Test Client** builds the second player: start it with `-join 127.0.0.1` to play along, or with `-bot perf` to measure the frame time.

---

## Architecture & Implementation Approaches

### Selected: Approach B — Session facade with a lobby provider

**Key statements**
- `ISessionService` is the only entry point for hosting, joining and leaving: `HostAsync`, `JoinAsync`, `LeaveAsync`, the current state, `OnPlayerJoined`, `OnPlayerLeaving`, `OnSessionEnded`.
- The interface is declared in Core; the implementation lives in `Armotheca.Networking` and is registered by its installer.
- `ILobbyProvider` hides where lobbies come from: Steam (either API), or none for local `UDPTransport` tests.
- Transport selection stays in `Settings_Network`; the facade applies it.
- The facade owns timeouts, the build and catalog version check, and the player-left signal other modules rely on.
- When a player leaves, the host-side facade raises `OnPlayerLeaving`. `LeaseReleaser`, a service of `SessionScope`, calls `PlayerBindings.ReleaseAll(playerId)` ([Core](../Core/_Core_Module.md#shared-types)) on it.

**Key decisions**
- Steam and PurrNet must stay edge concerns so the network library can be upgraded or replaced ([Network_Architecture §9](../Architectures/Network_Architecture.md#9-network-boundary)).
- The lobby implementation is still undecided (Week 3) and must not block or leak into other work.
- The application flow needs awaitable, cancellable host / join / leave with one failure path ([Application_Architecture §4](../Architectures/Application_Architecture.md#4-application-state-machine)).
- Disconnect handling in every module needs one authoritative player-left signal ([Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle)).
- The facade exposes session operations only; gameplay keeps using PurrNet inside its own `NetworkBehaviour`s.

### Rejected

- **Approach A — Callers use PurrNet and Steamworks directly:** SDK types and the open lobby choice spread into UI and application flow, every call site repeats timeout and failure handling, and nothing can be tested without Steam.

---

## Open Technical Questions

- Host migration: see [Technical Overview › Open Technical Decisions](../Technical_Overview.md#5-open-technical-decisions).
- Telemetry: keep PurrNet's anonymous telemetry in release builds or strip it with `PURRNET_NO_TELEMETRY`.

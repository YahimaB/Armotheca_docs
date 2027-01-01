---
id: Network_Architecture
type: architecture
level: distributed
status: Draft
---

# Network Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3](../Technical_Overview.md#3-architecture-principles) · **Design:** technical-only (no GDD system) · **Setup:** [_Networking_Module](../Networking/_Networking_Module.md) · **Principle:** [Networking-First](../../Development_Phases/Development_Roadmap.md#networking-first-principle)

The distributed view: who owns which state, how a change travels between peers, what each peer observes, and how the session survives joins and disconnects.

**Contents:** [1. Topology and Roles](#1-topology-and-roles) · [2. Authority Model](#2-authority-model) · [3. Command Pipeline](#3-command-pipeline) · [4. Replication Primitives](#4-replication-primitives) · [5. Interest Management](#5-interest-management) · [6. Time and Determinism](#6-time-and-determinism) · [7. Session Lifecycle](#7-session-lifecycle) · [8. Wire Format and Budgets](#8-wire-format-and-budgets) · [9. Network Boundary](#9-network-boundary) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

---

## 1. Topology and Roles

What runs where: [Global_Architecture §2](Global_Architecture.md#2-system-context). In host mode one process is both server and client, so code asks for a role, never for "the host player":

| Flag (PurrNet) | Means | Use it for |
| --- | --- | --- |
| `isServer` | This peer holds authority over game state | Guarding rule execution and mutation |
| `isOwner` | This peer's player owns the object | Reading input, owner movement, local camera |
| `isHost` | Server and client in one process | Almost never; logic written against `isHost` breaks either the host player or the remote clients |

---

## 2. Authority Model

One owner per piece of state. If two peers can write the same value, they diverge under latency; that is a defect. How each state is replicated, and how often, is in its module doc.

| State | Authority | Module doc |
| --- | --- | --- |
| Who is in the session, their name, colour and readiness | Host (`LobbyRoster`) | [Networking](../Networking/_Networking_Module.md#the-lobby) |
| Which scene the session is in | Host, through PurrNet's `ScenesModule` | [Networking](../Networking/_Networking_Module.md#the-session) |
| The network tick | Host, synced by PurrNet | [Core](../Core/_Core_Module.md#the-host-clock) |
| Settings of a machine | Each peer | [Core](../Core/_Core_Module.md#user-settings) |
| A character's transform | Its owner | [Movement](../Movement/_Movement_Module.md#networking) |
| A character's movement state | Its owner reports, the host stores | [Movement](../Movement/_Movement_Module.md#networking) |
| What a target is (open, locked, turned), and who holds it | Host | [Interaction](../Interaction/_Interaction_Module.md#networking) |
| What every slot of an inventory holds, and every loose stack of a scene | Host | [Inventory](../Inventory/_Inventory_Module.md#networking) |

---

## 3. Command Pipeline

Every state-changing feature follows this one path. A feature that needs a different path is a design smell and is raised before it is built.

- **Command / query separation.** Intents (commands) travel up and return nothing but a possible denial; state (queries) travels down as replication. A client never computes authoritative state for itself.
- **The host player takes the same path.** In host mode the RPC is a local call, but validation, mutation and replication still run, so single-player exercises the multiplayer code.
- **Movement is the documented exception:** the owner simulates its character and everyone else follows, so that it answers within a frame. What is traded for it: the host does not check where a character is, which is a decision and no gap in a co-op game ([_Movement_Module › Networking](../Movement/_Movement_Module.md#networking)).

```mermaid
sequenceDiagram
    autonumber
    participant IN as Input (owner client)
    participant CA as Component on client
    participant HA as Same component on host
    participant RU as Domain rules
    participant OB as Component on observers
    participant PV as Presentation

    IN->>CA: Action pressed
    CA->>PV: Cosmetic feedback (animation, sound)
    CA->>HA: ServerRpc intent (target ID, small values)
    HA->>HA: Guard: sender, ownership, range, state, rate
    alt accepted
        HA->>RU: Evaluate(model, input, definition, tick, rng)
        RU-->>HA: Result
        HA->>HA: Apply result to host model
        HA-->>OB: SyncVar / SyncList delta, or ObserversRpc event
        OB->>PV: C# event raised on every peer
    else rejected
        HA-->>CA: TargetRpc denial with reason (optional)
        CA->>PV: Cancel cosmetic feedback
    end
```

Rules for intents:

1. **An intent names what the player wants, not what should happen.** "I am ready", never "set the game to started".
2. **The sender is taken from the network's own metadata** (`RPCInfo.sender`, or the `PlayerID` a broadcast arrives with), never from a parameter. A client-supplied player ID is not trusted, and it is wrong when the host player calls.
3. **Payloads are IDs and small values.** No client-computed results, no collections of state.
4. **Guards run in a fixed order**: sender is allowed to act on this object → object is in a state that accepts the intent → spatial check (range, line of sight) → rate limit. The first failure ends the call.
5. **The handler is synchronous** between guard and mutation ([Application_Architecture §5](Application_Architecture.md#5-async-model)).
6. **Idempotence where cheap.** A repeated intent that changes nothing is not an error: `LobbyRoster.SetReady` returns `false` and nothing is sent.
7. **Cosmetic prediction is limited to things that cost nothing to undo.**

The built example is a player's interaction: the owner sends the target and the option, the host looks the option up again and has the target carry it out, and the target's state is replicated ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)). The lobby follows the path with broadcasts in place of RPCs.

---

## 4. Replication Primitives

Choosing the primitive is choosing the late-join and loss behaviour. The choice is made per piece of state, not per feature.

```mermaid
flowchart TD
    A{"Must a late joiner<br/>or re-observer know it?"}
    B{"Can peers derive it from<br/>replicated inputs with a pure function?"}
    C{"Is it continuous motion?"}
    D{"For one player only?"}
    E{"Does losing one matter?"}
    DER["Replicate the inputs only<br/>recompute on each peer"]
    SV["SyncVar, SyncSlots or SyncList<br/>state"]
    NT["NetworkTransform<br/>interpolated"]
    TR["TargetRpc"]
    ORR["ObserversRpc<br/>reliable"]
    ORU["ObserversRpc<br/>unreliable"]
    A -->|yes| B
    B -->|yes| DER
    B -->|no| C
    C -->|yes| NT
    C -->|no| SV
    A -->|no, transient| D
    D -->|yes| TR
    D -->|no| E
    E -->|yes| ORR
    E -->|no, cosmetic| ORU
```

- **State is not an event, and an event is not state.** Anything a player must see after joining late or after a hitch goes in a `SyncVar` / `SyncList`. An RPC that "sets up" state for observers is a late-join bug.
- **Derive instead of sending** when the function is pure: a countdown from an absolute tick.
- **Replicate the cause, present the effect.** Peers receive what happened and when; each plays its own animation, VFX and audio.
- **Change detection belongs to the model.** State is written only when the value changes.
- **Collections replicate as deltas,** never by re-sending the list by hand.
  - **A fixed number of places is a `SyncSlots`** ([_Core_Module](../Core/_Core_Module.md#unity-c-reference-code)), as the slots of an inventory: a change is one message, and a joiner gets all of them in one. It sends before anybody on the host hears of the change. PurrNet's `SyncArray` does it the other way round, so that a listener who changes the same slot again has the clients end with the older value.
  - **A list that grows and shrinks is a `SyncList`.** PurrNet sends a change of it twice and then the whole list once more, so it stays short: one per owner, never one for everything of a kind.

---

## 5. Interest Management

Relevance is scene-based. PurrNet replicates an object only to players that are in its scene, so no custom visibility code is needed.

The session scene is loaded as a **public** scene: every player who is connected is in it, and a player who joins later is sent it. `TwoPlayerTests` check this ([_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes)).

---

## 6. Time and Determinism

- **One clock.** Authoritative time is the PurrNet synced tick. Deadlines and start times are stored and replicated as **absolute ticks**; clients compute remaining time locally. A replicated "seconds remaining" value is wrong by the latency the moment it arrives, and drifts.
- **Tick-to-seconds conversion** happens in one place, [`IHostClock`](../Core/_Core_Module.md#the-host-clock) (`ToTicks`, `ToSeconds`, `SecondsUntil`, `SecondsSince`), using the tick rate, so changing the tick rate ([Overview §2](../Technical_Overview.md#2-target-specifications)) changes no tuning value. Definitions store seconds; the shell converts.
- **The determinism boundary is narrow on purpose.** Only pure functions over replicated inputs are recomputed on clients. Physics, navigation and floating-point simulation are never assumed to match between machines; the host's result is replicated.

How rules receive time and randomness: [Gameplay_Architecture §7](Gameplay_Architecture.md#7-inputs-to-rules).

---

## 7. Session Lifecycle

The states of one peer are in [Application_Architecture §4](Application_Architecture.md#4-application-flow). What happens at each event of a session:

| Event | Architectural rule |
| --- | --- |
| **Version check** | Peers must run the same build. A connecting client sends `Application.version` in PurrNet's [handshake](../Networking/_Networking_Module.md#the-session); the host denies a different version (`session.version_mismatch`) before the client is a player, and closes the connection. A lobby that is found on the network also advertises its version. |
| **Content check** | Peers must hold the same definitions, because state names them by their place in the catalog. The client sends the hash of its item catalog in the same request, and the host denies another one (`session.content_mismatch`). A new catalog of definitions that state refers to joins that hash ([Data §3](Data_Architecture.md#3-identity-and-the-definition-catalog)). |
| **Full session** | The same handshake denies a joiner beyond `NetworkSettings.MaxPlayers` (`session.full`). |
| **Late join** | Correct by construction when §4 is followed: the joiner receives the member list, the session scene and the spawned objects with their `SyncVar` / `SyncList` contents. A feature that needs a "send state to new player" RPC is using the wrong primitive. |
| **Disconnect mid-action** | Every host-side claim on a shared resource is a **lease** tied to a player. It is released when that player leaves. A lock that is not a lease is a stuck-state bug. The mechanism: [_Core_Module › Leases](../Core/_Core_Module.md#leases). |
| **Rejoin** | PurrNet's cookies give a returning player the same ID for as long as their game process lives (cookie scope `LiveWithProcess` on the network manager). The ID is all that is kept: the player lost their place in the roster when they left, and enters again through a new hello, not ready and with the lowest free colour. |
| **Host lost** | The session ends for everyone: each client's `SessionService` shuts down and raises `OnSessionEnded` with `session.host_lost`, and `AppFlow` loads the main menu ([Overview §5](../Technical_Overview.md#5-open-technical-decisions)). |

---

## 8. Wire Format and Budgets

- **Small value types.** Replicated structs are flat, contain no references and use the smallest sufficient integer types; enums are `byte`-backed, as `SessionState` is.
- **Quantize continuous values**: progress as a byte, directions as compressed vectors, timings as ticks.
- **Channels.** State and intents are reliable. Cosmetic events that are worthless when late are unreliable.
- **No per-tick traffic from idle objects.**

| Budget | Initial target | Status |
| --- | --- | --- |
| Tick rate | 30 Hz | Decided ([Overview §2](../Technical_Overview.md#2-target-specifications)) |
| Host upload, 4 players, worst case | ≤ 256 kbit/s total | Proposed; not measured |
| Client upload | ≤ 32 kbit/s | Proposed |
| Playable round-trip time | Up to 150 ms without gameplay-affecting artefacts | Proposed; drives the open decision on prediction and lag compensation ([Overview §5](../Technical_Overview.md#5-open-technical-decisions)) |

A feature that adds per-tick traffic states its cost in its module doc ([Definition of Done](../../Development_Phases/Development_Roadmap.md#networking-first-principle)).

---

## 9. Network Boundary

PurrNet is kept behind a boundary so that upgrading or replacing it is a contained job ([Overview §1](../Technical_Overview.md#why-these-choices-summary)).

| Zone | PurrNet types allowed | Contents |
| --- | --- | --- |
| `Domain/`, `Data/` of every module | None, but for the packing of `ItemValue` and `ItemStack` in Core | Rules, models, definitions. Players are identified by a plain `ulong` |
| `Runtime/` of every module | `NetworkBehaviour`, `NetworkModule`, `SyncVar`, `SyncList`, RPC attributes, `PlayerID`, `RPCInfo` | Thin adapters: guard, call rules, replicate |
| `Armotheca.Networking` | Everything | Session, lobby, transport, version check, the call that releases a leaving player's leases |
| `Armotheca.Core` | `NetworkBehaviour` (for `AbstractInjectedNetworkBehaviour`), `NetworkManager` (registered by `CoreInstaller`, read by `HostClock`) | Injection hook, host clock |

Trust model: sessions are private, between invited players, and PvE. Validation exists to keep one consistent world and to contain bugs, not to defeat a determined cheater. Every intent is still validated, because an unvalidated intent is also how an honest client with a bug corrupts the session.

---

## Testing Notes

- **§5, §7:** `TwoPlayerTests` prove with a second process that a late joiner enters the member list and loads the session scene, and that a killed client is removed and its lease released. What they check, and what is not tested: [_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes).
- **Per feature, from the first gameplay system on:** the Definition of Done checks: host + client, late join, disconnect mid-action, bandwidth note.

---

## Waits for Later Steps

- **Authority over every gameplay state** in §2 (health, progression beyond the treasury, doors, mobs): with its system.
- **Private scenes per realm** in §5, and what the host then pays: with Exploration.
- **The horde's share of the upload budget** (on `master` it raised the total to 384 kbit/s): with the horde.

---

## Open Technical Questions

- Confirm or replace the proposed bandwidth and latency budgets once a system sends per-tick traffic.
- Whether the version check should also happen before connecting, from what a lobby advertises.

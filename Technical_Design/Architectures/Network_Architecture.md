---
id: Network_Architecture
type: architecture
level: distributed
status: Draft
---

# Network Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3–4](../Technical_Overview.md#3-architecture-principles) · **Design:** [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md) · **Setup:** [_Networking_Module](../Networking/_Networking_Module.md) · **Principle:** [Networking-First](../../Development_Phases/Development_Roadmap.md#networking-first-principle) · **Related:** [Global_Architecture](Global_Architecture.md) · [Gameplay_Architecture](Gameplay_Architecture.md)

The distributed view: who owns which state, how a change travels between peers, what each peer observes, and how the session survives joins and disconnects. Package setup (PurrNet version, transport, rules preset) is in [_Networking_Module](../Networking/_Networking_Module.md); each gameplay module's own authority table is in its Networking section.

---

## 1. Topology and Roles

```mermaid
flowchart LR
    subgraph HOST["Host process"]
        direction TB
        SRV["Server role<br/>all authoritative state"]
        HCL["Local client role<br/>host player's input and view"]
        SRV <-->|in-process| HCL
    end
    C2["Client 2"]
    C3["Client 3"]
    C4["Client 4"]
    SRV <-->|Steam relay| C2
    SRV <-->|Steam relay| C3
    SRV <-->|Steam relay| C4
```

| Flag (PurrNet) | Means | Use it for |
| --- | --- | --- |
| `isServer` | This peer holds authority over game state | Guarding rule execution and mutation |
| `isOwner` | This peer's player owns the object | Reading input, owner movement, local camera |
| `isHost` | Server and client in one process | Almost never; logic written against `isHost` breaks either the host player or the remote clients |

Network Rules stay **ServerStrict** ([_Networking_Module](../Networking/_Networking_Module.md#setup)): only the host spawns, despawns, parents and assigns ownership.

---

## 2. Authority Model

One owner per piece of state. If two peers can write the same value, that is a defect.

| State | Authority | Replicated as | Rate | Module doc |
| --- | --- | --- | --- | --- |
| Character transform | Owner | `NetworkTransform`, owner authority | Tick (30 Hz) | [Movement](../Movement/_Movement_Module.md#networking) |
| Movement state, roll start tick | Owner reports, host stores | `SyncVar` | On change | [Movement](../Movement/_Movement_Module.md#networking) |
| Health, downed state | Host | `SyncVar` | On change | [Combat](../Combat/_Combat_Module.md#networking) |
| Attack resolution | Host | Result through health; cosmetic `[ObserversRpc]` | Per attack | [Combat](../Combat/_Combat_Module.md#networking) |
| Orb projectiles | Host resolves hits | `[ObserversRpc]` spawn event + deterministic local flight | Per cast | [Combat](../Combat/_Combat_Module.md#networking) |
| Carried items, backpack, equipped weapon | Host | `SyncVar` / `SyncList` | On change | [Interaction](../Interaction/_Interaction_Module.md#networking) |
| Continuous interaction progress | Host | Normalized value | ≤ 10 Hz | [Interaction](../Interaction/_Interaction_Module.md#networking) |
| Station contents and quality | Host | `SyncVar` / `SyncList` | On change | [Processing](../Processing/_Processing_Module.md#networking) |
| Socket contents, assembled weapon | Host | Component data; derived stats recomputed locally | On change | [Crafting](../Crafting/_Crafting_Module.md#networking) |
| Letters | Host | Created once with an absolute deadline tick | On change | [Orders](../Orders/_Orders_Module.md#networking) |
| Tier, currencies, owned doors | Host | Absolute values | On change | [Progression](../Progression/_Progression_Module.md#networking) |
| Door state, timestamps, members | Host | `SyncVar` / `SyncList`, absolute ticks | On change | [Door_Instances](../Exploration/Door_Instances.md#networking) |
| Nodes, drops | Host | Networked objects + cosmetic events | On change | [Resource_Nodes](../Exploration/Resource_Nodes.md#networking) |
| Mob transform and AI state | Host | Transform 10–20 Hz, state changes as events | See doc | [Mob_AI](../Exploration/Mob_AI.md#networking) |
| Ritual phase and progress | Host | Phase index, progress | 10 Hz | [Endgame](../Endgame/_Endgame_Module.md#networking) |
| UI, camera, audio, VFX, settings | Each peer | Not replicated | — | [Presentation_Architecture](Presentation_Architecture.md) |

The module doc wins on details; this table exists so the whole model can be read in one place.

---

## 3. Command Pipeline

The network form of the [single control flow](Global_Architecture.md#5-the-single-control-flow).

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

1. **An intent names what the player wants, not what should happen.** `RequestStrike(normalizedTiming)`, never `SetQuality(87)`.
2. **The sender is taken from the RPC metadata** (`RPCInfo.sender`), never from a parameter. A client-supplied player ID is not trusted.
3. **Payloads are IDs and small values**: a network object reference, a definition ID, a quantized float. No client-computed results, no collections of state.
4. **Guards run in a fixed order**: sender is allowed to act on this object → object is in a state that accepts the intent → spatial check (range, line of sight) → rate limit. The first failure ends the call.
5. **The handler is synchronous** between guard and mutation ([Application_Architecture §6](Application_Architecture.md#6-async-model)).
6. **Idempotence where cheap.** A repeated `HoldStop` or a duplicate `PlaceInSocket` for an occupied socket is a no-op, not an error; reliable channels still deliver duplicates of player impatience.
7. **Cosmetic prediction is limited to things that cost nothing to undo**: a swing animation, a button press sound, a progress bar that is corrected by the next update. Predicted item transfers and predicted damage are not done.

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
    SV["SyncVar or SyncList<br/>state"]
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

- **State is not an event, and an event is not state.** Anything a player must see after joining late, after entering a realm, or after a hitch goes in a `SyncVar` / `SyncList`. An RPC that "sets up" state for observers is a late-join bug.
- **Derive instead of sending** when the function is pure: weapon quality and base damage from the two components ([Crafting](../Crafting/_Crafting_Module.md#networking)), countdowns from an absolute tick, orb position from spawn tick and direction.
- **Replicate the cause, present the effect.** Peers receive "state became `Telegraph` at tick T", then each plays its own animation, VFX and audio.
- **Change detection belongs to the model.** A `SyncVar` is written only when the value changes; periodic values (progress) are quantized and rate-limited at the source.
- **Collections replicate as deltas** (`SyncList` operations), never by re-sending the list.

---

## 5. Interest Management

Relevance is scene-based. PurrNet replicates an object only to players that are in its scene, and realm instances are private scenes, so no custom visibility code is needed.

```mermaid
flowchart TB
    subgraph HOSTV["Host: loads and simulates everything active"]
        direction LR
        W["Workshop<br/>public"]
        RA["Realm A<br/>private"]
        RB["Realm B<br/>private"]
    end
    P1["Player 1 (host player)<br/>in Workshop"]
    P2["Player 2<br/>in Workshop"]
    P3["Player 3<br/>in Realm A"]
    P4["Player 4<br/>in Realm B"]
    W -->|observes| P1
    W -->|observes| P2
    W -->|observes| P3
    W -->|observes| P4
    RA -->|observes| P3
    RB -->|observes| P4
```

- Every player stays an observer of `Workshop` (public scene), so team state (letters, currencies, door states) reaches players inside realms without extra code.
- A realm's traffic reaches only its occupants. Bandwidth per client scales with what is around that player, not with the number of open realms.
- The host is the exception: it loads and simulates every active realm. Host cost is the scaling limit of the session ([Performance_Architecture §3](Performance_Architecture.md#3-the-host-is-the-bottleneck)).

Entering a realm:

```mermaid
sequenceDiagram
    autonumber
    participant PC as Player (owner client)
    participant DH as DimensionalDoor on host
    participant SM as PurrNet ScenesModule
    participant CL as Client scene loading
    participant CH as Character on owner

    PC->>DH: ServerRpc RequestEnter
    DH->>DH: Guard: CanEnter (door state, membership, range)
    DH->>SM: AddPlayerToScene(player, realm scene)
    SM-->>CL: Load private scene
    CL->>CL: RealmScope built, realm objects spawn and inject
    SM-->>DH: Player loaded scene
    DH->>DH: Add member, set occupied
    DH-->>CH: TargetRpc Teleport(entry anchor)
    CH->>CH: Move self, clear interpolation, fade in
```

The teleport is sent only after the host knows the client has loaded the scene; otherwise the character would arrive in an unloaded world. Leaving runs the same steps in reverse and ends with `RemovePlayerFromScene`. Door rules: [Door_Instances](../Exploration/Door_Instances.md).

---

## 6. Time and Determinism

- **One clock.** Authoritative time is the PurrNet synced tick. Deadlines and start times are stored and replicated as **absolute ticks** (`entryClosesAt`, roll start tick); clients compute remaining time locally. A replicated "seconds remaining" value is wrong by the latency the moment it arrives.
- **Rules never read a clock.** The shell reads `IHostClock.Tick` and passes it into the rule. `Time.time`, `Time.deltaTime` and `DateTime.Now` do not appear in `Domain/`.
- **Tick-to-seconds conversion** happens in one place, [`IHostClock`](../Core/_Core_Module.md#shared-types) (`ToTicks`, `ToSeconds`), using the tick rate, so changing the tick rate ([Overview §2](../Technical_Overview.md#2-target-specifications)) changes no tuning value. Definitions store seconds; the shell converts.
- **Randomness is host-only and seeded.** Rules receive a `System.Random` from the host; clients never roll. Each concern has its own stream derived from the realm seed (nodes, mobs, drops), so adding a roll to one stream does not shift the others ([Data_Architecture §7](Data_Architecture.md#7-randomness)).
- **The determinism boundary is narrow on purpose.** Only pure functions over replicated inputs are recomputed on clients. Physics, navigation and floating-point simulation are never assumed to match between machines; the host's result is replicated.

---

## 7. Session Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Connecting: join lobby
    Connecting --> Verifying: transport connected
    Verifying --> Loading: build and catalog match
    Verifying --> [*]: mismatch, refused with reason
    Loading --> Playing: workshop loaded, state received, character spawned
    Playing --> Disconnected: connection lost or player left
    Disconnected --> Connecting: rejoin (same identity)
    Disconnected --> [*]: session over
    Playing --> [*]: leave or host lost
```

| Event | Architectural rule |
| --- | --- |
| **Version check** | Peers must run the same build and the same definition catalog. The lobby advertises build version and catalog hash so mismatched players are stopped before connecting; the host verifies again on connect. |
| **Late join** | Correct by construction when §4 is followed: the joiner receives scene membership, spawned objects and `SyncVar` / `SyncList` contents. A feature that needs a "send state to new player" RPC is using the wrong primitive. |
| **Disconnect mid-action** | Every host-side claim on a shared resource is a **lease** tied to a player: a station's worker lock, a helper slot in a hold (`HoldProgress`), a door's record of who is inside, a ritual role. The owner of the claim implements `IPlayerBound` and registers with `PlayerBindings` ([Core](../Core/_Core_Module.md#shared-types)); when a player leaves, the session service raises `OnPlayerLeaving`, on which the session's `LeaseReleaser` calls `PlayerBindings.ReleaseAll(playerId)` once, and raises `OnPlayerLeft` after that. A lock whose owner is not registered is a stuck-state bug. |
| **Rejoin** | PurrNet cookie identity returns the same player ID, so membership and ownership can be restored ([_Networking_Module](../Networking/_Networking_Module.md#setup)). Whether the character and held items stay in the world is a GDD rule still open there. |
| **Host lost** | The session ends for everyone; clients go to the main menu with a reason ([Overview §8](../Technical_Overview.md#8-open-technical-decisions)). Progression since the last save on the host is lost, which is why saves follow every milestone ([Data_Architecture §6](Data_Architecture.md#6-persistence)). |

---

## 8. Wire Format and Budgets

- **Compact definition IDs.** Authoring and saves use string IDs (`Node_IronVein`). On the wire a definition is a 16-bit index into the definition catalog, which is identical on every peer because the catalog hash is checked on join ([Data_Architecture §3](Data_Architecture.md#3-identity-and-the-definition-catalog)). Strings are not sent in gameplay traffic.
- **Small value types.** Replicated structs are flat, contain no references and use the smallest sufficient integer types; enums are `byte`-backed (as `MovementStateId` already is).
- **Quantize continuous values**: progress as a byte, directions as compressed vectors, timings as ticks.
- **Channels.** State and intents are reliable. Cosmetic events that are worthless when late (footstep, hit spark) are unreliable.
- **No per-tick traffic from idle objects.** A station nobody uses, a node nobody harvests and a closed door send nothing.

| Budget | Initial target | Status |
| --- | --- | --- |
| Tick rate | 30 Hz | Decided ([Overview §2](../Technical_Overview.md#2-target-specifications)) |
| Host upload, 4 players, worst case (all realms occupied, hard caps reached) | ≤ 256 kbit/s total | Proposed; validate in the Phase 1 spike, step 3 ([_Networking_Module](../Networking/_Networking_Module.md#phase-1-spike-must-pass-before-committing-further)) |
| Client upload | ≤ 32 kbit/s | Proposed; same validation |
| Playable round-trip time | Up to 150 ms without gameplay-affecting artefacts | Proposed; drives the decision on prediction and lag compensation |

A feature that adds per-tick traffic states its cost in its module doc ([Definition of Done](../../Development_Phases/Development_Roadmap.md#networking-first-principle)).

---

## 9. Network Boundary

PurrNet is kept behind a boundary so that upgrading or replacing it is a contained job ([Overview §1](../Technical_Overview.md#why-these-choices-summary)).

| Zone | PurrNet types allowed | Contents |
| --- | --- | --- |
| `Domain/`, `Data/` of every module | None | Rules, models, definitions. Players are identified by a plain Core value, as `Door_Instances` already does with `ulong`. |
| `Runtime/` of every module | `NetworkBehaviour`, `SyncVar`, `SyncList`, RPC attributes, `PlayerID`, `RPCInfo` | Thin adapters: guard, call rules, replicate |
| `Armotheca.Networking` | Everything, plus Steamworks.NET | Session, lobby, transport selection, version check, the call that releases a leaving player's leases |
| `Armotheca.Core` | `NetworkBehaviour` (for `AbstractInjectedNetworkBehaviour`), the tick module inside the `IHostClock` implementation | Injection hook, host clock |

Trust model: sessions are private, between invited players, and PvE. Validation exists to keep one consistent world and to contain bugs, not to defeat a determined cheater. Every intent is still validated, because an unvalidated intent is also how an honest client with a bug corrupts the session.

---

## 10. Anti-patterns

| Anti-pattern | Why it fails | Use instead |
| --- | --- | --- |
| Client changes state and tells the host | Two writers, divergence under latency | Intent → host mutation → replication |
| RPC used to transfer state | Late joiners and re-observers miss it | `SyncVar` / `SyncList` |
| Player ID as an RPC parameter | Spoofable, and wrong when called by the host player | `RPCInfo.sender` |
| `if (isHost)` branches in gameplay | Host player behaves differently from clients | `isServer` for authority, `isOwner` for control |
| Replicating seconds remaining | Wrong by one latency, drifts | Absolute tick, local countdown |
| Spawning a networked object per visual effect or projectile | Spawn cost and bandwidth | Event + local pooled visual ([Combat](../Combat/_Combat_Module.md#networking)) |
| Client-side random roll | Unverifiable, non-reproducible | Host roll with seeded stream |
| Networked object per inventory item | Spawns for data | Item as a value in a `SyncList` ([Gameplay_Architecture §4](Gameplay_Architecture.md#4-items-are-data)) |
| `await` inside an intent handler before mutation | Check and change separated in time | Synchronous handler, or re-validate after the await |
| Lock without a lease | Stuck station after a disconnect | Owner implements `IPlayerBound`; its base class registers it with `PlayerBindings` |

---

## Testing Notes

- **Per feature:** the [Definition of Done](../../Development_Phases/Development_Roadmap.md#networking-first-principle) checks: host + client, late join, disconnect mid-action, bandwidth note.
- **PlayMode, host + client:** for each authority component, an intent from a non-allowed sender, from out of range and in the wrong state is rejected and changes nothing.
- **EditMode, lease release:** `PlayerBindings.ReleaseAll` reaches every registered owner and is harmless for a player who holds nothing.
- **PlayMode, lease release:** take every kind of lease, disconnect the client, assert all are free.
- **Latency:** PurrNet `NetworkSimulation` at the proposed 150 ms round trip with packet loss; the core loop completes without stuck state.
- **Soak:** 4 players, all realms open at hard caps, traffic measured against §8.

---

## Open Technical Questions

- Confirm or replace the proposed bandwidth and latency budgets after the Phase 1 spike.
- Where the version check runs: Steam lobby metadata only, or lobby metadata plus a PurrNet authentication step on connect.
- Disconnect rule for characters and held items: [_Networking_Module › Open Technical Questions](../Networking/_Networking_Module.md#open-technical-questions).
- Prediction and lag compensation remain off; the trigger for revisiting is the latency test above making combat timing ([M_Sword_Swing](../../GDD/02_Systems/Combat/M_Sword_Swing.md), [M_Magic_Orb](../../GDD/02_Systems/Combat/M_Magic_Orb.md)) feel unfair to remote players.

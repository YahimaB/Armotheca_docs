---
id: Global_Architecture
type: architecture
level: system
status: Draft
---

# Global Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Design:** [Vision](../../GDD/00_Overview/Vision.md) · [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md)

The system-level view: what runs where, which architectural style the game follows, and which trade-offs it accepts.

**Contents:** [1. Architectural Drivers](#1-architectural-drivers) · [2. System Context](#2-system-context) · [3. Architectural Style](#3-architectural-style) · [4. Key Trade-offs](#4-key-trade-offs) · [5. Evolution](#5-evolution) · [Open Technical Questions](#open-technical-questions)

---

## 1. Architectural Drivers

The requirements that shape the structure, ordered by how much they constrain it.

| Driver | Source | Architectural consequence |
| --- | --- | --- |
| 1–4 player co-op, one player hosts, drop-in / drop-out | [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md), [Overview §2](../Technical_Overview.md#2-target-specifications) | Host-authoritative client-server inside one binary; every feature has exactly one networked code path ([Networking-First](../../Development_Phases/Development_Roadmap.md#networking-first-principle)). |
| 60 FPS on mid-tier PC and Steam Deck | [Overview §2](../Technical_Overview.md#2-target-specifications) | Allocation-free steady state, host cost bounded by hard caps, presentation gated by relevance ([Performance_Architecture](Performance_Architecture.md)). |
| Young network library (PurrNet) | [Overview §1](../Technical_Overview.md#why-these-choices-summary) | Network code is an adapter around rules that never see PurrNet types; the library can be upgraded or replaced without touching rules. |
| Content grows by data, not code | [Overview §3](../Technical_Overview.md#3-architecture-principles) | Definitions (ScriptableObjects) are the extension point; a new realm, mob, material or recipe needs no new class ([Data_Architecture](Data_Architecture.md)). |
| Small team, 13-month production | [Development Roadmap](../../Development_Phases/Development_Roadmap.md) | One module per GDD system, compiler-enforced boundaries, one repeated slice shape per mechanic ([Module_Architecture](Module_Architecture.md), [Gameplay_Architecture](Gameplay_Architecture.md)). |
| Rules must be verifiable without a network session | [Overview §3](../Technical_Overview.md#3-architecture-principles) | Functional core (pure rules, EditMode tests), imperative shell (Unity and PurrNet). |

---

## 2. System Context

Every player runs the same executable. The role (host or client) is chosen at runtime; there is no dedicated server build and no backend service.

```mermaid
flowchart LR
    subgraph HOST["Host player's machine: one process"]
        direction TB
        HS["Server role<br/>authoritative simulation"]
        HC["Client role<br/>input and presentation"]
        SAVE[("Save file<br/>team progression")]
        HS --- HC
        HS --> SAVE
    end
    subgraph STEAM["Steam"]
        direction TB
        LOBBY["Lobbies<br/>invites and member list"]
        RELAY["Relay network<br/>game traffic"]
    end
    C1["Client peer<br/>player 2"]
    C2["Client peers<br/>players 3 and 4"]

    HOST <--> RELAY
    C1 <--> RELAY
    C2 <--> RELAY
    HOST -.-> LOBBY
    C1 -.-> LOBBY
    C2 -.-> LOBBY
```

- **Star topology.** Clients talk only to the host. A client never sends game data to another client, so authority and validation have one location.
- **Listen server.** The host process holds both roles; which flag code asks for is in [Network_Architecture §1](Network_Architecture.md#1-topology-and-roles).
- **External systems are edge concerns.** Steam (lobby, relay) is touched only by `Armotheca.Networking`; the file system only by the save service in `Armotheca.Progression`. Everything else is reachable through an interface, so tests replace it with a fake and `UDPTransport` replaces Steam locally.
- **Persistence is host-local.** Progression is saved on the host's machine and replicated to clients as session state. Clients persist only their own settings, in `PlayerPrefs` ([Data_Architecture §1](Data_Architecture.md#1-data-categories)).

---

## 3. Architectural Style

Three styles, one per axis. Each is a constraint, not a suggestion.

| Axis | Style | Meaning here |
| --- | --- | --- |
| Across machines | **Host-authoritative client-server** with owner-authoritative movement | State changes only on the host. Clients send intents and render replicated results ([Network_Architecture](Network_Architecture.md)). |
| Inside one process, by feature | **Modular monolith** | Thirteen module assemblies with an acyclic, layered dependency graph; one assembly per GDD system ([Module_Architecture](Module_Architecture.md)). |
| Inside one module, by responsibility | **Functional core, imperative shell** (a reduced Ports and Adapters) | Rules are pure C#. `NetworkBehaviour`s and `MonoBehaviour`s are adapters that feed them and publish their results ([Gameplay_Architecture](Gameplay_Architecture.md)). |

Rejected styles and why:

- **ECS / data-oriented design.** No performance need at these entity counts ([Overview §1](../Technical_Overview.md#why-these-choices-summary)). The discipline it brings (data separate from behaviour) is kept through the definition / model split.
- **Global event bus, message broker or static events.** They hide who talks to whom, leak subscriptions and make ordering implicit. Events are raised by the object that owns the state and subscribed to explicitly.
- **Singleton managers, service locator, static mutable state.** Hidden dependencies, undefined initialisation order, state that survives a session, untestable. Replaced by field injection and anchors ([Dependency_Injection](../Core/Dependency_Injection.md)).
- **Deep `MonoBehaviour` inheritance and "manager of everything" classes.** Rigid, prone to merge conflicts, not reusable. Behaviour is composed from components on a prefab; inheritance is limited to one technical base (`AbstractInjectedNetworkBehaviour`) and small abstract contracts.

---

## 4. Key Trade-offs

| Decision | Gain | Cost accepted | Mitigation |
| --- | --- | --- | --- |
| Player-hosted, no dedicated server | No server cost, no backend | Host machine bears simulation of every active realm; session ends when the host leaves | Hard caps per realm, presentation gating on the host, host migration tracked as an open decision ([Overview §5](../Technical_Overview.md#5-open-technical-decisions)) |
| Host authority for everything except movement | One source of truth, simple reasoning, cheap late join | Client actions wait one round trip for confirmation | Immediate cosmetic feedback on the client; prediction (PurrDiction) stays available if playtests demand it |
| Owner-authoritative movement | Responsive controls at any latency | Host cannot fully prevent movement cheats | Plausibility checks on the host; acceptable for friends-only co-op PvE |
| Rules free of Unity and PurrNet | EditMode tests, replaceable network layer | Adapter code and mapping between models and replicated fields | One fixed slice shape so the mapping is mechanical ([Gameplay_Architecture §1](Gameplay_Architecture.md#1-the-mechanic-slice)) |
| One assembly per module | Compiler-enforced boundaries, faster incremental compile | Cross-module calls need a deliberate dependency or a port | Layered graph and port rules ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)) |
| Private scene per realm instance | Interest management without custom code, clients load only their realm | Host loads every active realm | Memory budget per realm, realm unloads when empty ([Realm_Loading](../Exploration/Realm_Loading.md)) |

---

## 5. Evolution

How the architecture absorbs the changes that are already foreseeable. Content and feature additions: [Gameplay_Architecture §8](Gameplay_Architecture.md#8-extension-recipes).

| Change | Touches | Does not touch |
| --- | --- | --- |
| PurrNet upgrade or replacement | Simulation shell of each module, `Armotheca.Networking`, `AbstractInjectedNetworkBehaviour` | Domain, data, presentation views |
| Client-side prediction for combat | Combat and Movement shells | Rules (already deterministic and tick-driven) |
| Host migration | `Armotheca.Networking`, save / snapshot path | Rules; depends on models being serializable, which the data architecture already requires |
| Unity 6.7 LTS upgrade | Engine layer, package versions ([Overview §4](../Technical_Overview.md#4-engine-upgrade-plan)) | Module structure |
| Dedicated server (not planned) | Presentation stripping, session bootstrap | Possible because presentation never feeds simulation |

---

## Open Technical Questions

- Host migration and realm loading strategy: [Overview §5](../Technical_Overview.md#5-open-technical-decisions).
- The proposals these documents add on top of the Technical Overview are listed in [_Architecture_Map › Proposed Decisions](_Architecture_Map.md#proposed-decisions).

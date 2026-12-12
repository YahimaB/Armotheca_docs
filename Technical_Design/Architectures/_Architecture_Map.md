---
id: _Architecture_Map
type: map
status: Draft
---

# Architecture Map

> **Overview:** [Technical Overview](../Technical_Overview.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Design:** technical-only (no GDD system) · **Rules for tech docs:** `docs-technical-design` skill

The architecture of *Armotheca* described level by level. These documents are cross-cutting: they say how the whole is structured and which rules every module follows. They do not replace the module docs, which say how one module is built.

**Order of authority:** GDD (rules and values) → [Technical Overview](../Technical_Overview.md) (stack and principles) → the architecture documents here (structure and rules across modules) → module docs (implementation). When two disagree, the earlier one wins and the later one is corrected.

---

## Documents

| Level | Document | Answers |
| --- | --- | --- |
| System | [Global_Architecture](Global_Architecture.md) | What runs where, which architectural styles apply, the one control flow, the main trade-offs |
| Static structure | [Module_Architecture](Module_Architecture.md) | Assemblies, module layers, dependency rules, ports, composition root |
| Runtime structure | [Application_Architecture](Application_Architecture.md) | Boot, scenes, scopes and lifetimes, application state machine, async and update model |
| Distributed | [Network_Architecture](Network_Architecture.md) | Authority, command pipeline, replication primitives, interest management, time, session lifecycle |
| Mechanics | [Gameplay_Architecture](Gameplay_Architecture.md) | The mechanic slice, pattern per module, entity composition, items, state machines, cross-module flow |
| Data | [Data_Architecture](Data_Architecture.md) | Definitions, identity and catalog, runtime models, wire and save shapes, persistence, randomness, memory |
| Presentation | [Presentation_Architecture](Presentation_Architecture.md) | UI pattern, navigation, input, animation, VFX, audio |
| Cross-cutting | [Performance_Architecture](Performance_Architecture.md) | Budgets, frame and tick pipeline, host cost, allocation, scalability limits |

```mermaid
flowchart TD
    TO["Technical Overview<br/>stack and principles"]
    GA["Global Architecture<br/>system, styles, control flow"]
    MA["Module Architecture<br/>assemblies, dependency rules"]
    AA["Application Architecture<br/>boot, scenes, scopes, async"]
    NA["Network Architecture<br/>authority, replication"]
    GP["Gameplay Architecture<br/>mechanic slice, state machines"]
    DA["Data Architecture<br/>definitions, models, saves"]
    PA["Presentation Architecture<br/>UI, input, audio, VFX"]
    PF["Performance Architecture<br/>budgets, scaling"]
    MD["Module docs<br/>one per Armotheca.Module"]

    TO --> GA
    GA --> MA
    GA --> AA
    MA --> NA
    AA --> NA
    MA --> DA
    NA --> GP
    DA --> GP
    GP --> PA
    GP --> MD
    PA --> MD
    PF -. constrains .-> NA
    PF -. constrains .-> GP
    PF -. constrains .-> PA
```

**Reading order.** New to the project: Global → Module → Gameplay, then the module doc you will work in. Building a networked feature: Gameplay §1 → Network §3–4 → the module doc. Adding content: Data §2–3 and Gameplay §8.

**Diagrams** are written in [Mermaid](https://mermaid.js.org) inside the Markdown, so they are versioned with the text. They render in Obsidian, in the Claude desktop app, on Git hosts, in Rider and VS Code with a Mermaid plugin, and at mermaid.live by pasting a block.

---

## Pattern Catalogue

Patterns used across the code base, each with the one place that defines how it is applied here.

| Pattern | Applied to | Defined in |
| --- | --- | --- |
| Host-authoritative client-server | All game state except movement | [Network §2](Network_Architecture.md#2-authority-model) |
| Command / query separation (intent up, state down) | Every state change | [Global §5](Global_Architecture.md#5-the-single-control-flow), [Network §3](Network_Architecture.md#3-command-pipeline) |
| Functional core, imperative shell | Every mechanic | [Gameplay §1](Gameplay_Architecture.md#1-the-mechanic-slice) |
| Modular monolith, layered | Assemblies | [Module §2](Module_Architecture.md#2-module-layers) |
| Dependency Inversion (ports in Core) | Upward and sideways module communication | [Module §5](Module_Architecture.md#5-ports) |
| Dependency Injection, composition root, installers | Services | [Dependency_Injection](../Core/Dependency_Injection.md), [Module §6](Module_Architecture.md#6-composition-root) |
| Runtime Anchor | References from a longer to a shorter lifetime | [Module §5](Module_Architecture.md#binding-a-port-to-its-implementer) |
| Observer (C# events) | Simulation → presentation, lower → higher module | [Gameplay §6](Gameplay_Architecture.md#6-cross-module-collaboration) |
| State (class per state) | Movement, application flow | [Gameplay §5](Gameplay_Architecture.md#5-state-machines) |
| Data-driven finite state machine | Mobs, doors, stations, ritual phases | [Gameplay §5](Gameplay_Architecture.md#5-state-machines) |
| Strategy | Attacks (`IAttack`), process steps (`IProcessStep`), mob archetypes | [Gameplay §2](Gameplay_Architecture.md#2-pattern-per-module) |
| Factory Method | Attack profiles and step settings create their runtime object | [Gameplay §2](Gameplay_Architecture.md#2-pattern-per-module) |
| Template shell with composed steps | Workstations | [Gameplay §1](Gameplay_Architecture.md#1-the-mechanic-slice) |
| Chain of guards | Damage gates (roll, post-hit, downed) | [Gameplay §2](Gameplay_Architecture.md#2-pattern-per-module) |
| Specification | Commission criteria | [Gameplay §2](Gameplay_Architecture.md#2-pattern-per-module) |
| Director | Mob pacing, ritual | [Gameplay §2](Gameplay_Architecture.md#2-pattern-per-module) |
| Component composition | Player, mobs, workstations | [Gameplay §3](Gameplay_Architecture.md#3-entity-composition) |
| Flyweight, immutable value objects | Items, weapon components | [Gameplay §4](Gameplay_Architecture.md#4-items-are-data), [Data §4](Data_Architecture.md#4-runtime-models) |
| Registry | Definition catalog | [Data §3](Data_Architecture.md#3-identity-and-the-definition-catalog) |
| Repository, Memento, versioned migration | Saves | [Data §6](Data_Architecture.md#6-persistence) |
| Lease (`IPlayerBound`) | Locks and memberships released on disconnect | [Network §7](Network_Architecture.md#7-session-lifecycle) |
| Injected UI components and services | UI | [Presentation §3](Presentation_Architecture.md#3-ui-pattern) |
| Object Pool | Networked objects, VFX, audio, widgets | [Performance §5](Performance_Architecture.md#5-memory-and-allocation) |
| Time-slicing | Mob AI per realm, realm population | [Performance §4](Performance_Architecture.md#4-update-and-scheduling-rules) |

---

## Banned Practices

Each has caused real damage in Unity projects of this kind. The replacement is not optional.

| Practice | Problem | Replacement |
| --- | --- | --- |
| Singletons, static managers, static mutable state | Hidden dependencies, state surviving a session, untestable | Injected services, anchors |
| `FindObjectOfType`, `GameObject.Find`, tag or name lookups | Slow, order-dependent, breaks across scenes | Serialized references, injection |
| Global event bus, static events | Invisible coupling, leaks, undefined order | Events on the owning object |
| `SendMessage`, `Invoke`, string-based reflection | No compile-time checking | Interfaces, direct calls |
| Coroutines, `async void`, `Task` | Uncancellable, unobservable errors, allocation | UniTask with cancellation |
| Writing to ScriptableObject definitions at runtime | Corrupts design data in the Editor | Runtime models |
| Rules inside `MonoBehaviour` / `NetworkBehaviour` | Cannot be unit-tested, tied to the network library | Pure rules called by the shell |
| Client-side state changes, state sent by RPC | Desync, broken late join | Intent → host → `SyncVar` |
| `Time.time` or `UnityEngine.Random` in rules | Non-deterministic, differs per peer | Host tick and seeded streams |
| Deep `MonoBehaviour` inheritance, "manager of everything" classes | Rigid, merge conflicts, no reuse | Composition, one concern per component |
| Logic in animation events or UI callbacks | Presentation becomes authoritative | Tick-based data; UI sends intents |
| `Update` that polls for changes | Wasted frames, hidden latency | Events |
| Script Execution Order to fix ordering | Fragile global configuration | Explicit calls or event order |
| Per-frame allocation, LINQ in hot paths | GC spikes | Rules in [Performance §5](Performance_Architecture.md#5-memory-and-allocation) |
| Code outside an assembly definition | No boundaries, slow compile | One `.asmdef` per module |

---

## Proposed Decisions

The architecture documents stay within the decisions of the [Technical Overview](../Technical_Overview.md). Where they had to go further to be complete, the addition is listed here as a proposal. Each is written into the documents as the recommended design and becomes binding when approved; a rejected proposal is removed from the document it appears in.

| # | Proposal | Document | Affects |
| --- | --- | --- | --- |
| 1 | Five module layers and downward-only dependencies. Already in [_Module_Map](../_Module_Map.md) and the reference code, including `Orders → Progression` | [Module §2–3](Module_Architecture.md#2-module-layers) | Orders, Progression |
| 2 | Ports in Core for the listed module crossings. Already in the reference code, except `IObtainableMaterialsSource` | [Module §5](Module_Architecture.md#5-ports) | Core, Exploration, Orders, Progression |
| 3 | **Approved 2026-12-12.** Six scopes that follow lifetime, one module installer per module and scope; `RootScope`, `SessionScope` and `LocalPlayerScope` stay in Core | [Module §6](Module_Architecture.md#6-composition-root), [Dependency_Injection](../Core/Dependency_Injection.md#scopes) | Every module |
| 4 | **Approved 2026-12-12.** Networked objects placed in a scope's scene are registered in that scope; `Anchor<T>` only bridges to a shorter lifetime | [Module §5](Module_Architecture.md#binding-a-port-to-its-implementer) | Core, Orders, Progression, Endgame, Combat, Exploration, UI |
| 5 | Folder layout inside a module (`Data`, `Domain`, `Runtime`, `View`) with one namespace | [Module §4](Module_Architecture.md#4-inside-a-module) | [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure) |
| 6 | Rule-free local services (input, audio, settings, definition catalog, logging) live in Core | [Module §2](Module_Architecture.md#2-module-layers), [Presentation §2](Presentation_Architecture.md#2-where-presentation-code-lives) | [_Core_Module](../Core/_Core_Module.md) scope |
| 7 | `AppFlow` application state machine. The `ISessionBound` reset contract is replaced by `SessionScope` (see 3) | [Application §3–4](Application_Architecture.md#3-scopes-and-lifetimes) | Networking, Core |
| 8 | Leases for every host-side lock and membership: `IPlayerBound` owners registered with `PlayerBindings` | [Network §7](Network_Architecture.md#7-session-lifecycle) | Core, Networking, Processing, Exploration, Endgame |
| 9 | Definition catalog with catalog hash; 16-bit wire IDs; build and catalog check on join | [Data §3](Data_Architecture.md#3-identity-and-the-definition-catalog), [Network §7–8](Network_Architecture.md#7-session-lifecycle) | Core, Networking; string IDs in replicated data |
| 10 | Initial bandwidth and latency targets | [Network §8](Network_Architecture.md#8-wire-format-and-budgets) | Phase 1 spike acceptance |
| 11 | Save sections per module (`ISaveSection`), schema version with migrations, atomic write off the main thread | [Data §6](Data_Architecture.md#6-persistence) | Progression, Endgame |
| 12 | Separate random streams per concern | [Data §7](Data_Architecture.md#7-randomness) | Exploration, Orders |
| 13 | Injected components and services for UI; navigation service; input context stack | [Presentation §3–5](Presentation_Architecture.md#3-ui-pattern) | UI, Core |
| 14 | Realm scenes split into Simulation and Presentation roots; presentation gating on the host | [Performance §3](Performance_Architecture.md#3-the-host-is-the-bottleneck) | Realm scene authoring, Exploration |
| 15 | Initial frame budget split; AI time-slicing per realm; allocation tests and milestone gates | [Performance §1, §4, §8](Performance_Architecture.md#1-budgets) | All modules, production process |

Stack-level questions raised here (asset loading with or without Addressables, localisation, tween library) are not decided in these documents; they are noted in the Open Technical Questions of [Data_Architecture](Data_Architecture.md#open-technical-questions) and [Presentation_Architecture](Presentation_Architecture.md#open-technical-questions) and belong in [Technical Overview §8](../Technical_Overview.md#8-open-technical-decisions) once taken up.

---

## Maintenance

- A change to a principle or to the stack is made in the Technical Overview first, then here.
- A module doc that needs to break a rule from these documents says so explicitly and links the rule, so the exception is visible and reviewable.
- A new architecture document is added to the table above, to the README structure tree, and gets the same front matter (`id`, `type: architecture`, `level`, `status`).

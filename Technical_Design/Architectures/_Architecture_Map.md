---
id: _Architecture_Map
type: map
status: Draft
---

# Architecture Map

> **Overview:** [Technical Overview](../Technical_Overview.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Design:** technical-only (no GDD system) · **Rules for tech docs:** `docs-technical-design` skill

The architecture of *Armotheca*, level by level: how the whole is structured and which rules every module follows. How one module is built is in its module doc.

**Order of authority:** GDD (rules and values) → [Technical Overview](../Technical_Overview.md) (stack and principles) → the architecture documents here (structure and rules across modules) → module docs (implementation). When two disagree, the earlier one wins and the later one is corrected.

---

## Documents

| Level | Document | Answers |
| --- | --- | --- |
| System | [Global_Architecture](Global_Architecture.md) | What runs where, which architectural styles apply, the main trade-offs |
| Static structure | [Module_Architecture](Module_Architecture.md) | Assemblies, module layers, dependency rules, layout inside a module, ports |
| Runtime structure | [Application_Architecture](Application_Architecture.md) | Boot, scenes, when scopes exist, application state machine, async and update model |
| Distributed | [Network_Architecture](Network_Architecture.md) | Authority, command pipeline, replication primitives, interest management, time, session lifecycle |
| Mechanics | [Gameplay_Architecture](Gameplay_Architecture.md) | The mechanic slice, pattern per module, entity composition, items, state machines, cross-module flow |
| Data | [Data_Architecture](Data_Architecture.md) | Definitions, identity and catalog, runtime models, wire and save shapes, persistence, randomness, memory |
| Presentation | [Presentation_Architecture](Presentation_Architecture.md) | Where presentation code lives, input, animation, VFX, audio |
| Cross-cutting | [Performance_Architecture](Performance_Architecture.md) | Frame budget, host cost, scheduling, allocation, scalability limits |

```mermaid
flowchart TD
    TO["Technical Overview<br/>stack and principles"]
    GA["Global Architecture<br/>system, styles, trade-offs"]
    MA["Module Architecture<br/>assemblies, dependency rules"]
    AA["Application Architecture<br/>boot, scenes, async, update"]
    NA["Network Architecture<br/>authority, replication"]
    GP["Gameplay Architecture<br/>mechanic slice, state machines"]
    DA["Data Architecture<br/>definitions, models, saves"]
    PA["Presentation Architecture<br/>input, animation, audio, VFX"]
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

## Proposed Decisions

The architecture documents stay within the decisions of the Technical Overview. Where they had to go further to be complete, the addition is listed here as a proposal. Each is written into the documents as the recommended design and becomes binding when approved and then leaves this list; a rejected proposal is removed from the document it appears in.

| # | Proposal | Document | Affects |
| --- | --- | --- | --- |
| 1 | Five module layers and downward-only dependencies. Already in [_Module_Map](../_Module_Map.md) and the reference code, including `Orders → Progression` | [Module §2–3](Module_Architecture.md#2-module-layers) | Orders, Progression |
| 2 | Ports in Core for the listed module crossings. Already in the reference code, except `IObtainableMaterialsSource` | [Module §5](Module_Architecture.md#5-ports) | Core, Exploration, Orders, Progression |
| 5 | Folder layout inside a module (`Data`, `Domain`, `Runtime`, `View`) with one namespace | [Module §4](Module_Architecture.md#4-inside-a-module) | [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure) |
| 6 | Rule-free local services (input, audio, settings, definition catalog, logging) live in Core | [Module §2](Module_Architecture.md#2-module-layers), [Presentation §2](Presentation_Architecture.md#2-where-presentation-code-lives) | [_Core_Module](../Core/_Core_Module.md) scope |
| 7 | `AppFlow` application state machine. The `ISessionBound` reset contract is replaced by `SessionScope` ([Dependency_Injection](../Core/Dependency_Injection.md#scopes)) | [Application §3–4](Application_Architecture.md#3-scopes-and-lifetimes) | Networking, Core |
| 8 | Leases for every host-side lock and membership: `IPlayerBound` owners registered with `PlayerBindings` | [Network §7](Network_Architecture.md#7-session-lifecycle) | Core, Networking, Processing, Exploration, Endgame |
| 9 | Definition catalog with catalog hash; 16-bit wire IDs; build and catalog check on join | [Data §3](Data_Architecture.md#3-identity-and-the-definition-catalog), [Network §7–8](Network_Architecture.md#7-session-lifecycle) | Core, Networking; string IDs in replicated data |
| 10 | Initial bandwidth and latency targets | [Network §8](Network_Architecture.md#8-wire-format-and-budgets) | Phase 1 spike acceptance |
| 11 | Save sections per module (`ISaveSection`), schema version with migrations, atomic write off the main thread | [Data §6](Data_Architecture.md#6-persistence) | Progression, Endgame |
| 12 | Separate random streams per concern | [Data §7](Data_Architecture.md#7-randomness) | Exploration, Orders |
| 13 | Injected components and services for UI; navigation service; input context stack | [_UI_Module › Rules](../UI/_UI_Module.md#rules), [Navigation](../UI/_UI_Module.md#navigation), [Presentation §3](Presentation_Architecture.md#3-input) | UI, Core |
| 14 | Realm scenes split into Simulation and Presentation roots; presentation gating on the host | [Performance §2](Performance_Architecture.md#2-the-host-is-the-bottleneck) | Realm scene authoring, Exploration |
| 15 | Initial frame budget split; AI time-slicing per realm; allocation tests and milestone gates | [Performance §1, §3, §7](Performance_Architecture.md#1-budgets) | All modules, production process |

Stack-level questions raised here (asset loading with or without Addressables, localisation, tween library) are not decided in these documents; they are noted in the Open Technical Questions of [Data_Architecture](Data_Architecture.md#open-technical-questions) and [Presentation_Architecture](Presentation_Architecture.md#open-technical-questions) and belong in [Technical Overview §5](../Technical_Overview.md#5-open-technical-decisions) once taken up.

---

## Maintenance

- A change to a principle or to the stack is made in the Technical Overview first, then here.
- A module doc that needs to break a rule from these documents says so explicitly and links the rule, so the exception is visible and reviewable.
- A new architecture document is added to the table above, to the README structure tree, and gets the same front matter (`id`, `type: architecture`, `level`, `status`).

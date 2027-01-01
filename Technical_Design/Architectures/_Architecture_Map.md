---
id: _Architecture_Map
type: map
status: Draft
---

# Architecture Map

> **Overview:** [Technical Overview](../Technical_Overview.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Design:** technical-only (no GDD system) · **Rules for tech docs:** `docs-technical-design` skill

The architecture of *Armotheca*, level by level: how the whole is structured and which rules every module follows. How one module is built is in its module doc.

**Order of authority:** GDD (rules and values) → [Technical Overview](../Technical_Overview.md) (stack and principles) → the architecture documents here (structure and rules across modules) → module docs (implementation). When two disagree, the earlier one wins and the later one is corrected.

**On the `rebuild` branch** each of these documents holds the rules that bind every module, and describes the build only as far as it is back ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)). A section whose subject is not back keeps its heading and number and says in one line which system it waits for.

---

## Documents

| Level | Document | Answers |
| --- | --- | --- |
| System | [Global_Architecture](Global_Architecture.md) | What runs where, which architectural styles apply, the main trade-offs |
| Static structure | [Module_Architecture](Module_Architecture.md) | Assemblies, module layers, dependency rules, layout inside a module, ports |
| Runtime structure | [Application_Architecture](Application_Architecture.md) | Boot, scenes, when scopes exist, application flow, async and update model |
| Distributed | [Network_Architecture](Network_Architecture.md) | Authority, command pipeline, replication primitives, time, session lifecycle |
| Mechanics | [Gameplay_Architecture](Gameplay_Architecture.md) | The mechanic slice, entity composition, state machines, events between modules, inputs to rules |
| Data | [Data_Architecture](Data_Architecture.md) | Definitions, identity, runtime models, local settings |
| Presentation | [Presentation_Architecture](Presentation_Architecture.md) | How presentation is attached to the simulation, where its code lives |
| Cross-cutting | [Performance_Architecture](Performance_Architecture.md) | Frame budget, scheduling, allocation, process |

```mermaid
flowchart TD
    TO["Technical Overview<br/>stack and principles"]
    GA["Global Architecture<br/>system, styles, trade-offs"]
    MA["Module Architecture<br/>assemblies, dependency rules"]
    AA["Application Architecture<br/>boot, scenes, async, update"]
    NA["Network Architecture<br/>authority, replication"]
    GP["Gameplay Architecture<br/>mechanic slice, state machines"]
    DA["Data Architecture<br/>definitions, models, settings"]
    PA["Presentation Architecture<br/>views and events"]
    PF["Performance Architecture<br/>budgets, rules"]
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

**Reading order.**

- **New to the project:** [Technical Overview](../Technical_Overview.md) → [Global](Global_Architecture.md) → [Module](Module_Architecture.md) → [Dependency_Injection](../Core/Dependency_Injection.md) → [Application](Application_Architecture.md) → [_Core_Module](../Core/_Core_Module.md), then the module doc you will work in.
- **Building a networked feature:** [Dependency_Injection](../Core/Dependency_Injection.md) → [Gameplay §1](Gameplay_Architecture.md#1-the-mechanic-slice) → [Network §3–4](Network_Architecture.md#3-command-pipeline) → the module doc.

**Diagrams** are written in [Mermaid](https://mermaid.js.org) inside the Markdown, so they are versioned with the text. They render in Obsidian, in the Claude desktop app, on Git hosts, in Rider and VS Code with a Mermaid plugin, and at mermaid.live by pasting a block.

---

## Proposed Decisions

The architecture documents stay within the decisions of the Technical Overview. Where they had to go further to be complete, the addition is listed here as a proposal. Each is written into the documents as the recommended design and becomes binding when approved and then leaves this list; a rejected proposal is removed from the document it appears in. The numbers are those of `master`, so that a proposal keeps its number when it returns.

| # | Proposal | Document | Affects |
| --- | --- | --- | --- |
| 1 | Module layers and downward-only dependencies | [Module §2–3](Module_Architecture.md#2-module-layers) | Every module |
| 2 | Ports in Core for module crossings | [Module §5](Module_Architecture.md#5-ports) | Core |
| 5 | Folder layout inside a module (`Data`, `Domain`, `Runtime`, `View`) with one namespace | [Module §4](Module_Architecture.md#4-inside-a-module) | [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure) |
| 6 | Rule-free local services live in Core. Built: the settings service and the input service | [Module §2](Module_Architecture.md#2-module-layers) | [_Core_Module](../Core/_Core_Module.md) scope |
| 7 | `AppFlow` as the one entry point of the application, over the states of the session service; what belongs to a session lives in `SessionScope`, so nothing is reset by hand | [Application §2–4](Application_Architecture.md#2-boot-sequence) | Networking, Core |
| 8 | Leases for every host-side lock and membership: `IPlayerBound` owners registered with `PlayerBindings` | [Network §7](Network_Architecture.md#7-session-lifecycle) | Core, Networking |
| 10 | Initial bandwidth and latency targets | [Network §8](Network_Architecture.md#8-wire-format-and-budgets) | Acceptance of every networked feature |
| 13 | Injected components and services for the interface, one navigation service, input contexts | [Presentation §3](Presentation_Architecture.md#3-input) | [_UI_Module](../UI/_UI_Module.md), [_Core_Module › Input](../Core/_Core_Module.md#input) |
| 15 | Initial frame budget split; allocation tests; measuring on the reference machines in later phases | [Performance §1, §7](Performance_Architecture.md#1-budgets) | All modules, production process |

---

## Waits for Later Steps

- **Proposal 9** (one definition catalog for every type, with wire IDs): the item catalog and its hash in the join check are built ([Data §3](Data_Architecture.md#3-identity-and-the-definition-catalog)). The shared catalog and the wire IDs wait for the second type of definition that crosses the network.
- **Proposal 12** (random streams): open. Letters and the merchant each have a `System.Random` of their own, without a logged seed.
- **Proposal 14** (realm scenes split into simulation and presentation): with Exploration.

---

## Maintenance

- A change to a principle or to the stack is made in the Technical Overview first, then here.
- A module doc that needs to break a rule from these documents says so explicitly and links the rule, so the exception is visible and reviewable.
- A new architecture document is added to the table above, to the README structure tree, and gets the same front matter (`id`, `type: architecture`, `level`, `status`).

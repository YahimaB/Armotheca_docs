---
id: Module_Architecture
type: architecture
level: static-structure
status: Draft
---

# Module Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Naming:** [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure)

The static structure of the code: which assemblies exist, which way dependencies may point, how a module is laid out inside, and how modules reach each other without becoming coupled.

**Contents:** [1. Assemblies](#1-assemblies) · [2. Module Layers](#2-module-layers) · [3. Dependency Rules](#3-dependency-rules) · [4. Inside a Module](#4-inside-a-module) · [5. Ports](#5-ports) · [6. Enforcement](#6-enforcement) · [Open Technical Questions](#open-technical-questions)

---

## 1. Assemblies

Each module is one assembly ([_Module_Map](../_Module_Map.md)). The assembly graph is the architecture: a dependency that is not in an `.asmdef` cannot be written by accident.

| Assembly | Location | References | Notes |
| --- | --- | --- | --- |
| `Armotheca.<Module>` | `Scripts/<Module>/` | Only the modules allowed by §3, plus the packages it uses | `autoReferenced: false`; references are listed explicitly |
| `Armotheca.<Module>.Tests.EditMode` | `Tests/EditMode/<Module>/` | Its module, NUnit | Domain and data validation; no scene, no network |
| `Armotheca.<Module>.Tests.PlayMode` | `Tests/PlayMode/<Module>/` | Its module, PurrNet, test helpers | Host + client behaviour |
| `Armotheca.Editor` | `Scripts/Editor/` | Any module | Editor-only tooling (validators, catalog builder); never referenced by runtime assemblies |
| `Armotheca.DevTools` | `Scripts/DevTools/` | Any module | Test tools for a running game (game driver, client bot, performance probe) and the development starts: the void factory prototype, a sandbox with everything unlocked and the [Test_Labs](../Automation/Test_Labs.md), each with its own save folder (**Armotheca › Play** and **Armotheca › Labs** in the Editor, `-prototype`, `-sandbox` or `-lab` in a development build); never referenced by a module |

- Types are `internal` unless another module needs them; tests get access through `InternalsVisibleTo`. A small public surface is what keeps a module replaceable.
- No code lives in `Assembly-CSharp`. A script outside an `.asmdef` folder has no boundaries and slows compilation; it fails review.
- Third-party code keeps its own assemblies and is referenced only by the modules that need it (Steamworks.NET only by `Armotheca.Networking`).

---

## 2. Module Layers

Modules are grouped into five layers. A layer is a ranking for dependencies, not a folder.

| Layer | Modules | Role |
| --- | --- | --- |
| L0 Foundation | Core, Networking | Shared value types, contracts (ports), dependency-injection base, rule-free local services; session, lobby and transport |
| L1 Mechanics | Inventory (designed, not built), Movement, Interaction, Combat, Crafting | What a player character and an item can do, independent of the workshop loop. Inventory references Core only and lies below the others |
| L2 Team state | Progression | The team's persistent state: research, currencies, owned doors, save |
| L3 Features | Processing, Orders, Automation, Exploration, Endgame, Market | The game loop built from mechanics and team state. Within the layer Automation references Processing and Orders, Endgame Processing, Market Automation |
| L4 Presentation | UI, Feedback | Views, sounds, music and particles of every module; nothing depends on them |

Every module may reference Core, and L4 may reference every module below it. Which module references which: [_Module_Map](../_Module_Map.md#modules).

---

## 3. Dependency Rules

1. **Acyclic.** The assembly graph has no cycles; Unity refuses cyclic `.asmdef` references, so this rule is enforced by the compiler.
2. **Downward only.** A module references modules in lower layers, or in its own layer when no cycle results. Never upward.
3. **Nothing references UI.** A module that needs to show something raises an event ([Presentation_Architecture](Presentation_Architecture.md)).
4. **Core references no module.** It may depend on PurrNet, VContainer and UniTask only.
5. **Upward and sideways communication is inverted.** A lower module that needs something from a higher one declares a port (interface) in Core, or raises an event the higher module subscribes to (§5).
6. **Data follows the same graph.** A `*Definition` may reference definitions of lower modules only. A cross-reference upward is stored as an ID and resolved through the definition catalog ([Data_Architecture §3](Data_Architecture.md#3-identity-and-the-definition-catalog)).
7. **Adding a dependency is a design change.** It is made in the `.asmdef` and in _Module_Map in the same commit.

Choosing how module A reaches module B:

```mermaid
flowchart TD
    Q1{"Is B in a lower layer,<br/>or same layer without a cycle?"}
    Q2{"Does A need an answer<br/>from B?"}
    DIRECT["Reference B directly<br/>add the asmdef reference"]
    EVENT["A raises a C# event<br/>B subscribes"]
    PORT["A declares a port in Core<br/>B implements it"]
    Q1 -->|yes| DIRECT
    Q1 -->|no| Q2
    Q2 -->|"no, A only notifies"| EVENT
    Q2 -->|"yes, A queries or commands"| PORT
```

---

## 4. Inside a Module

Every module uses the same internal layout. Folders organise files; the namespace stays `Armotheca.<Module>` for every folder.

```
Scripts/<Module>/
├── Armotheca.<Module>.asmdef
├── Data/            # *Definition, *Settings, *Profile, *Table, *Recipe (ScriptableObjects)
├── Domain/          # rules (static, pure), runtime models, value objects, state machines
├── Runtime/         # NetworkBehaviours and MonoBehaviours: authority, local control
├── View/            # presentation attached to this module's prefabs (animation, VFX, audio hooks)
└── <Module>Installer.cs, <Module>SessionInstaller.cs, <Module>PlayerInstaller.cs   # registrations per scope, only those the module needs
```

The folders are responsibility layers. Dependencies point downwards only:

```mermaid
flowchart TB
    subgraph PRES["Presentation: every peer"]
        PR["UI components and listeners"]
        V["Views: uGUI, Animator, VFX, audio"]
    end
    subgraph SHELL["Simulation shell: MonoBehaviour and NetworkBehaviour"]
        NB["Authority components<br/>validate intents, replicate results"]
        LC["Local components<br/>input, camera, owner movement"]
    end
    subgraph DOMAIN["Domain: plain C#"]
        RULES["Rules<br/>pure functions"]
        MODEL["Runtime models<br/>state machines, value objects"]
    end
    subgraph DATA["Data"]
        DEF["Definitions<br/>ScriptableObjects"]
    end
    subgraph INFRA["Infrastructure services: VContainer"]
        SVC["Session, save, input, audio,<br/>realm loading, definition catalog"]
    end
    subgraph ENGINE["Engine and packages"]
        U["Unity 6.3, URP, Input System,<br/>PurrNet, Steamworks.NET, UniTask"]
    end

    PR --> V
    PR --> NB
    NB --> RULES
    NB --> MODEL
    LC --> MODEL
    RULES --> DEF
    MODEL --> DEF
    NB --> SVC
    LC --> SVC
    SVC --> U
    NB --> U
    V --> U
```

| Layer | Folder | May depend on | Must not contain or reference | Test level |
| --- | --- | --- | --- | --- |
| Presentation | `View/`, and `Armotheca.UI` | Events and read-only state of `Runtime/`, `Data/` | Domain mutators; RPCs other than through `Runtime/` methods | PlayMode, manual |
| Simulation shell | `Runtime/` | `Domain/`, `Data/`, injected services, PurrNet | Presentation, direct file or Steam access | PlayMode (host + client) |
| Domain | `Domain/` | `Data/`, Core value types, `System.*`, Unity math structs | `MonoBehaviour`, PurrNet, VContainer, `UnityEngine.Time`, `UnityEngine.Random`, `Physics`, `Debug.Log` in hot paths | EditMode |
| Data | `Data/` | Unity asset types, Core, lower modules' definitions | Runtime state, methods with side effects | EditMode validation |
| Infrastructure | Services in `Runtime/` | Engine, packages, external SDKs | Game rules | PlayMode, fakes in EditMode |

What each part of a mechanic does: [Gameplay_Architecture §1](Gameplay_Architecture.md#1-the-mechanic-slice).

`View/` holds presentation that belongs to a prefab of this module (a mob's animation driver, an anvil's spark listener). Screens, HUD and world-space interfaces live in `Armotheca.UI` ([Presentation_Architecture §2](Presentation_Architecture.md#2-where-presentation-code-lives)).

---

## 5. Ports

A port is an interface declared in `Armotheca.Core` so that two modules can cooperate without either referencing the other (Dependency Inversion). The module that owns the state implements it; the other consumes it.

Known crossings and their ports. All are declared in [Core › Shared Types](../Core/_Core_Module.md#shared-types) unless marked as proposed:

| Crossing | Port (in Core) | Implemented by | Consumed by |
| --- | --- | --- | --- |
| Door price, required tier and ID, owned-at-start flag | `IDoorOffer` | Exploration (`DoorDefinition`) | Progression (`PurchaseDoor`) |
| Materials required by active letters | `IRequiredMaterialsSource` | Orders | Exploration (population guarantees) |
| Materials obtainable through owned doors | `IObtainableMaterialsSource` | Exploration | Orders (letter generation) |
| Strength of a treatment in this realm | `ITreatmentForecast` (declared in Combat, since Exploration references it) | Exploration (`DoorForecast`) | Combat (`AttackCompiler`) |
| Releasing the locks and memberships of a leaving player | `IPlayerBound`, collected by `PlayerBindings` | Every host-side lock or membership (stations, nodes, doors) | Networking (player left) |

Port rules:

- A port is **narrow**: the few members the consumer needs, expressed in Core types and primitives (IDs, value structs). It never exposes a `NetworkBehaviour`, a `SyncVar` or a definition from a higher module.
- A port is **owned by its consumer's need**, not shaped like the implementer's class. If two consumers need different things, they get two ports (Interface Segregation).
- Ports are for crossing module boundaries. Inside a module, classes reference each other directly.
- Before adding a port, check whether an event is enough (§3 flowchart). A port that only returns `void` is an event in disguise.

How the consumer obtains the implementer: [Dependency_Injection](../Core/Dependency_Injection.md#binding-a-port-to-its-implementer).

---

## 6. Enforcement

A rule that is not checked decays. Each rule has a mechanical check where one exists.

| Rule | Check |
| --- | --- |
| Acyclic, downward-only module graph | `.asmdef` references; an EditMode test parses every `Armotheca.*.asmdef` and asserts each reference points to the same or a lower layer |
| Domain free of Unity behaviour and PurrNet | Domain types are built with `new` in EditMode tests; a type that needs a scene or a network session cannot be tested there and fails review |
| No singletons or static state | Review; an EditMode test reflects over `Armotheca.*` assemblies and fails on non-constant, non-readonly static fields outside an allow-list |
| Every registration resolves | The registration test in [Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes), extended to every installer |
| Definitions valid and unique | Data validation tests ([Data_Architecture §2](Data_Architecture.md#2-definitions)) |

If domain purity is violated repeatedly, the fallback is a second assembly per module (`Armotheca.<Module>.Domain` with no PurrNet reference). That changes the "one module = one assembly" rule and needs approval.

---

## Open Technical Questions

- Port members in Core are reference code; they are final when the first consumer is implemented.

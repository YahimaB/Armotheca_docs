---
id: Module_Architecture
type: architecture
level: static-structure
status: Draft
---

# Module Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Naming:** [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure)

The static structure of the code: which assemblies exist, which way dependencies may point, how a module is laid out inside, and how modules reach each other without becoming coupled.

**Contents:** [1. Assemblies](#1-assemblies) · [2. Module Layers](#2-module-layers) · [3. Dependency Rules](#3-dependency-rules) · [4. Inside a Module](#4-inside-a-module) · [5. Ports](#5-ports) · [6. Enforcement](#6-enforcement) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

---

## 1. Assemblies

Each module is one assembly ([_Module_Map](../_Module_Map.md)). The assembly graph is the architecture: a dependency that is not in an `.asmdef` cannot be written by accident.

| Assembly | Location | References | Notes |
| --- | --- | --- | --- |
| `Armotheca.<Module>` | `Scripts/<Module>/` | Only the modules allowed by §3, plus the packages it uses | `autoReferenced: false`; references are listed explicitly |
| `Armotheca.Tests.EditMode` | `Tests/EditMode/` | The modules it tests, PurrNet, VContainer, NUnit | Rules, the registrations of the installers and the checks of §6; no session |
| `Armotheca.Tests.PlayMode` | `Tests/PlayMode/` | The modules it tests, PurrNet, VContainer, UniTask | A hosted session, alone and with a second process |
| `Armotheca.Editor` | `Scripts/Editor/` | Any module | Editor-only tooling; never referenced by runtime assemblies. Built: `Build/TestClientBuilder.cs`, `Ui/PlainUiBuilder.cs` with the files beside it ([_UI_Module › The Prefabs](../UI/_UI_Module.md#the-prefabs)), `Items/ItemBuilder.cs` with its table ([Items › Data](../Inventory/Items.md#data)), `Stations/StationBuilder.cs` with its table ([_Processing_Module › Data](../Processing/_Processing_Module.md#data)), `Orders/ClientBuilder.cs` with its table ([_Orders_Module › Data](../Orders/_Orders_Module.md#data)), `Building/PieceBuilder.cs` with its table ([_Building_Module › Data](../Building/_Building_Module.md#data)), and `Progression/ResearchBuilder.cs` and `GoodsBuilder.cs` with theirs ([_Progression_Module › Data](../Progression/_Progression_Module.md#data)) |
| `Armotheca.DevTools` | `Scripts/DevTools/` | Any module | Test tools for a running game; compiled in the Editor and in development builds only, and referenced only by the test assemblies. `ContentTests` holds every assembly under `Scripts` to its layer and fails for one that its table does not name. Built: the game driver and the client bot ([_Movement_Module](../Movement/_Movement_Module.md#unity-c-reference-code)), the test targets ([_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets)), and the test items ([_Inventory_Module › Test Content](../Inventory/_Inventory_Module.md#test-content)) |

- No code lives in `Assembly-CSharp`. A script outside an `.asmdef` folder has no boundaries and slows compilation; it fails review.
- Third-party code keeps its own assemblies (`Assets/ThirdParty`) and is referenced only by the modules that need it.

---

## 2. Module Layers

Modules are grouped into five layers. A layer is a ranking for dependencies, not a folder.

| Layer | Modules that are back | Role |
| --- | --- | --- |
| L0 Foundation | Core, Networking | Dependency-injection base, contracts (ports), rule-free local services; session, lobby and transport |
| L1 Mechanics | Movement, Interaction, Inventory, Crafting | What a player character and an item can do, independent of the workshop loop. Interaction references Movement and Inventory, and Crafting, the rules of what a weapon is, Inventory |
| L2 Team state | Progression | What the team has earned and knows: the treasury, research, and the merchant. Every feature may ask it |
| L3 Features | Processing, Orders, Building, Transport. Orders and Building reference Processing, and Transport references Building | The game loop built from mechanics and team state |
| L4 Presentation | UI | Views, sounds, music and particles of every module; nothing depends on them |

Every module may reference Core, and L4 may reference every module below it. Which module references which, and which modules are not back: [_Module_Map](../_Module_Map.md#modules). A module that comes back or is new gets its layer here ([Adding a Module](#adding-a-module)).

---

## 3. Dependency Rules

1. **Acyclic.** The assembly graph has no cycles; Unity refuses cyclic `.asmdef` references, so this rule is enforced by the compiler.
2. **Downward only.** A module references modules in lower layers, or in its own layer when no cycle results. Never upward.
3. **Nothing references UI.** A module that needs to show something raises an event ([Presentation_Architecture](Presentation_Architecture.md)).
4. **Core references no module.** It may depend on PurrNet, VContainer, UniTask and Unity's Input System only.
5. **Upward and sideways communication is inverted.** A lower module that needs something from a higher one declares a port (interface) in Core, or raises an event the higher module subscribes to (§5).
6. **Data follows the same graph.** A `*Definition` may reference definitions of lower modules only. A cross-reference upward is stored as an ID.
7. **Adding a dependency is a design change.** It is made in the `.asmdef` and in _Module_Map in the same commit. A new module takes more: [Adding a Module](#adding-a-module).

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
├── Data/            # *Definition, *Settings (ScriptableObjects)
├── Domain/          # rules (pure), runtime models, value objects, contracts
├── Runtime/         # services, NetworkBehaviours and MonoBehaviours: authority, local control
├── View/            # presentation attached to this module's prefabs
└── <Module>Installer.cs, <Module>SessionInstaller.cs, <Module>PlayerInstaller.cs   # registrations per scope, only those the module needs
```

A module has only the folders it needs: Core and Networking have `Data/`, `Domain/` and `Runtime/`, Inventory has all four.

The folders are responsibility layers. Dependencies point downwards only:

| Layer | Folder | May depend on | Must not contain or reference | Test level |
| --- | --- | --- | --- | --- |
| Presentation | `View/`, and the UI module | Events and read-only state of `Runtime/`, `Data/` | Domain mutators; RPCs other than through `Runtime/` methods | PlayMode, manual |
| Simulation shell | `Runtime/` | `Domain/`, `Data/`, injected services, PurrNet | Presentation | PlayMode |
| Domain | `Domain/` | `Data/`, Core value types, `System.*`, Unity math structs | `MonoBehaviour`, PurrNet, VContainer, `UnityEngine.Time`, `UnityEngine.Random`, `Physics` | EditMode |
| Data | `Data/` | Unity asset types, Core, lower modules' definitions | Runtime state, methods with side effects | EditMode |
| Infrastructure | Services in `Runtime/` | Engine, packages, external SDKs | Game rules | PlayMode |

Two cases stand a little outside the table:

- **A definition may implement a contract of its own module's `Domain/`** and call its pure rules: `ItemFilterDefinition` is an `IItemFilter` that is data ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)).
- **The values of an item in Core's `Domain/` know PurrNet's packing,** because they are what is replicated ([Items › Architecture](../Inventory/Items.md#architecture--implementation-approaches)).

What each part of a mechanic does: [Gameplay_Architecture §1](Gameplay_Architecture.md#1-the-mechanic-slice).

### Adding a Module

In this order, and in one change:

1. **Approval.** The owner of the game approves a new module. A module that comes back with its step of the [Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order) is approved already.
2. **The folder** `Scripts/<Module>/` with `Armotheca.<Module>.asmdef`: `autoReferenced: false` and only the references it needs. That is `Armotheca.Core` and the lower modules it uses; `VContainer` for its installers and `[Inject]` fields; `PurrNet.Runtime` if it has networked components; `UniTask` if it has async code.
3. **Its layer** in the table of [§2](#2-module-layers).
4. **Its row** in [_Module_Map](../_Module_Map.md#modules), with what it depends on, and its module doc. Unless it is technical-only it has a GDD system of the same name. Its folder is in [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure).
5. **Its entry in the layer list of `ContentTests`** ([§6](#6-enforcement)). The test assemblies reference the module once they test it.
6. **One installer per scope** it registers something in: `<Module>Installer` for the application, `<Module>SessionInstaller` for the session, `<Module>PlayerInstaller` for the local player ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).
7. **Each installer in the `_installers` list of its scope,** ordered by layer: a component on `PF_RootScope` for the application, on the root object of the `Workshop` scene for the session, on `Local_Player_Scope` of `PF_Player` for the local player. An installer that is missing from the list registers nothing; `RegistrationTests` fail on it.

---

## 5. Ports

A port is an interface declared in `Armotheca.Core` so that two modules can cooperate without either referencing the other (Dependency Inversion). The module that owns the state implements it; the other consumes it.

Crossings that are built:

| Crossing | Port (in Core) | Implemented by | Consumed by |
| --- | --- | --- | --- |
| Releasing the locks and memberships of a leaving player | `IPlayerBound` ([_Core_Module › Leases](../Core/_Core_Module.md#leases)) | Every host-side lock or membership; today `InteractionExecutor`, for a player's hold, and `PlayerSave`, for what a player has | Networking, when a player leaves |
| Who a player is from one session to the next | `IPlayerKeys` ([_Core_Module › Saving](../Core/_Core_Module.md#saving)) | Networking, from the hello of each player | Inventory, which remembers what each player has |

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
| Acyclic, downward-only module graph | `.asmdef` references; `ContentTests.Modules_only_reference_their_own_or_lower_layers` reads the `.asmdef` of every module in its layer list and asserts each reference points to the same or a lower layer. A reference to an `Armotheca.*` module that is missing from the list fails too |
| Nothing searches the scene | `ContentTests.Game_code_does_not_search_the_scene` |
| Domain free of Unity behaviour and PurrNet | Domain types are built with `new` in EditMode tests, so a type that needs a scene or a network session cannot be tested there. The test assembly references PurrNet, so a PurrNet type in `Domain/` does not fail a test: review finds it |
| No singletons or static state | Review |
| Definitions agree with the design and with each other | `ItemListTests` hold the item definitions to the item list of the design; `ItemTests` check IDs, names and references between definitions ([Items › Testing Notes](../Inventory/Items.md#testing-notes)); `StationListTests` do the same for the stations and their recipes ([_Processing_Module › Testing Notes](../Processing/_Processing_Module.md#testing-notes)), and `OrderSheetTests` for the clients ([_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes)) |
| Every registration resolves, and no two services need each other | `RegistrationTests` and `ContainerTests` ([Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes)) |

---

## Waits for Later Steps

- **Validation of a definition in the Editor** (`OnValidate`, a validator before a build): with the first definitions that are edited by hand. The item definitions are written by a script and checked by tests ([§6](#6-enforcement)).

---

## Open Technical Questions

- A reflection test that fails on mutable static fields outside an allow-list is described on `master` and was never built; decide whether it is worth having when the first gameplay module is back.

---
id: Module_Architecture
type: architecture
level: static-structure
status: Draft
---

# Module Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §7](../Technical_Overview.md#7-code-organization) · **Modules:** [_Module_Map](../_Module_Map.md) · **Naming:** [Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure) · **Related:** [Dependency_Injection](../Core/Dependency_Injection.md) · [Global_Architecture](Global_Architecture.md)

The static structure of the code: which assemblies exist, which way dependencies may point, how a module is laid out inside, and how modules reach each other without becoming coupled. The list of modules and the GDD docs they implement stays in [_Module_Map](../_Module_Map.md).

---

## 1. Assemblies

One module = one `Armotheca.<Module>` namespace = one assembly definition ([Assets Naming §3](../../Guidelines/Assets_Naming.md#3-assets-folder-structure)). The assembly graph is the architecture: a dependency that is not in an `.asmdef` cannot be written by accident.

| Assembly | Location | References | Notes |
| --- | --- | --- | --- |
| `Armotheca.<Module>` | `Scripts/<Module>/` | Only the modules allowed by §3, plus the packages it uses | `autoReferenced: false`; references are listed explicitly |
| `Armotheca.<Module>.Tests.EditMode` | `Tests/EditMode/<Module>/` | Its module, NUnit | Domain and data validation; no scene, no network |
| `Armotheca.<Module>.Tests.PlayMode` | `Tests/PlayMode/<Module>/` | Its module, PurrNet, test helpers | Host + client behaviour |
| `Armotheca.Editor` | `Scripts/Editor/` | Any module | Editor-only tooling (validators, catalog builder); never referenced by runtime assemblies |

- Types are `internal` unless another module needs them; tests get access through `InternalsVisibleTo`. A small public surface is what keeps a module replaceable.
- No code lives in `Assembly-CSharp`. A script outside an `.asmdef` folder fails review.
- Third-party code keeps its own assemblies and is referenced only by the modules that need it (Steamworks.NET only by `Armotheca.Networking`).

---

## 2. Module Layers

Modules are grouped into five layers. A layer is a ranking for dependencies, not a folder.

```mermaid
flowchart TB
    subgraph L4["L4 Presentation"]
        UI
    end
    subgraph L3["L3 Features"]
        Orders
        Processing
        Exploration
        Endgame
    end
    subgraph L2["L2 Team state"]
        Progression
    end
    subgraph L1["L1 Mechanics"]
        Interaction
        Combat
        Crafting
        Movement
    end
    subgraph L0["L0 Foundation"]
        Core
        Networking
    end

    UI --> Orders
    UI --> Processing
    UI --> Exploration
    UI --> Endgame
    Orders --> Crafting
    Orders --> Progression
    Processing --> Crafting
    Processing --> Interaction
    Exploration --> Combat
    Exploration --> Interaction
    Exploration --> Progression
    Endgame --> Progression
    Endgame --> Processing
    Interaction --> Movement
    Combat --> Movement
    Progression --> Core
    Crafting --> Interaction
    Movement --> Core
```

| Layer | Modules | Role |
| --- | --- | --- |
| L0 Foundation | Core, Networking | Shared value types, contracts (ports), dependency-injection base, rule-free local services; session, lobby and transport |
| L1 Mechanics | Movement, Interaction, Combat, Crafting | What a player character and an item can do, independent of the workshop loop |
| L2 Team state | Progression | The team's persistent state: tier, currencies, owned doors, save |
| L3 Features | Processing, Orders, Exploration, Endgame | The game loop built from mechanics and team state |
| L4 Presentation | UI | Views of every module; nothing depends on it |

Every module may reference Core; those edges are drawn only where Core is the only module dependency. UI may reference any module in L1–L3 that it displays; only its edges to L3 are drawn.

**How this graph relates to [_Module_Map](../_Module_Map.md).** The map's `Depends on` column follows the reference code, and the graph above matches it:

- `Orders → Progression`: Orders reads the shop tier for letter generation and grants commission rewards by calling `ShopProgressionManager.AddRewards` ([_Orders_Module](../Orders/_Orders_Module.md#unity-c-reference-code)).
- `Progression → Exploration` is gone. Progression reads door price and tier gate through the `IDoorOffer` port in Core (§5), which removed the Progression ↔ Exploration cycle.
- `Exploration` reads the materials required by active letters through the `IRequiredMaterialsSource` port ([Realm_Loading](../Exploration/Realm_Loading.md#unity-c-reference-code)), so neither module references the other.
- `Endgame → Processing` and `Crafting → Interaction` follow from the selected approaches: ritual phases reuse process steps, and the assembly bench composes `ItemSocket`.

---

## 3. Dependency Rules

1. **Acyclic.** The assembly graph has no cycles; Unity refuses cyclic `.asmdef` references, so this rule is enforced by the compiler.
2. **Downward only.** A module references modules in lower layers, or in its own layer when no cycle results. Never upward.
3. **Nothing references UI.** A module that needs to show something raises an event ([Presentation_Architecture](Presentation_Architecture.md)).
4. **Core references no module.** It may depend on PurrNet, VContainer, UniTask and the Input System only.
5. **Upward and sideways communication is inverted.** A lower module that needs something from a higher one declares a port (interface) in Core, or raises an event the higher module subscribes to (§5).
6. **Data follows the same graph.** A `*Definition` may reference definitions of lower modules only. A cross-reference upward is stored as an ID and resolved through the definition catalog ([Data_Architecture §3](Data_Architecture.md#3-identity-and-the-definition-catalog)).
7. **Adding a dependency is a design change.** It is made in the `.asmdef`, in [_Module_Map](../_Module_Map.md) and in this document in the same commit.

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

Every module uses the same internal layout, mirroring the [layer model](Global_Architecture.md#4-layer-model). Folders organise files; the namespace stays `Armotheca.<Module>` for every folder.

```
Scripts/<Module>/
├── Armotheca.<Module>.asmdef
├── Data/            # *Definition, *Settings, *Profile, *Table, *Recipe (ScriptableObjects)
├── Domain/          # rules (static, pure), runtime models, value objects, state machines
├── Runtime/         # NetworkBehaviours and MonoBehaviours: authority, local control
├── View/            # presentation attached to this module's prefabs (animation, VFX, audio hooks)
└── <Module>Installer.cs   # container registrations, only if the module owns services (§6)
```

```mermaid
classDiagram
    direction LR
    class Definition {
        <<ScriptableObject>>
        +Id string
        +tuning fields
    }
    class Rules {
        <<static pure>>
        +Evaluate(model, input, definition) Result
    }
    class Model {
        <<plain C#>>
        state fields
        +Apply(result)
    }
    class Authority {
        <<NetworkBehaviour>>
        -SyncVar replicated state
        +RequestAction() ServerRpc
        +OnStateChanged event
    }
    class View {
        <<MonoBehaviour>>
        +Render(state)
    }
    class Port {
        <<interface in Core>>
    }
    Authority --> Rules : calls on host
    Authority --> Model : owns on host
    Rules --> Definition : reads
    Model --> Definition : reads
    View --> Authority : subscribes to events
    Authority ..|> Port : implements when needed
```

| Folder | Depends on | Forbidden inside |
| --- | --- | --- |
| `Data/` | Unity asset types, Core, lower modules' definitions | Runtime state, methods with side effects |
| `Domain/` | `Data/`, Core, `System.*`, Unity math structs | `MonoBehaviour`, PurrNet, VContainer, `UnityEngine.Time`, `UnityEngine.Random`, `Physics`, `Debug.Log` in hot paths |
| `Runtime/` | `Domain/`, `Data/`, PurrNet, injected services | UI, direct file or Steam access |
| `View/` | `Runtime/` events and read-only state, `Data/` | Calling domain mutators, sending RPCs other than through `Runtime/` methods |

`View/` holds presentation that belongs to a prefab of this module (a mob's animation driver, an anvil's spark listener). Screens, HUD and world-space interfaces live in `Armotheca.UI` ([Presentation_Architecture §2](Presentation_Architecture.md#2-where-presentation-code-lives)).

---

## 5. Ports

A port is an interface declared in `Armotheca.Core` so that two modules can cooperate without either referencing the other (Dependency Inversion). The module that owns the state implements it; the other consumes it.

Known crossings and their ports. All are declared in [Core › Shared Types](../Core/_Core_Module.md#shared-types) unless marked as proposed:

| Crossing | Port (in Core) | Implemented by | Consumed by |
| --- | --- | --- | --- |
| Door price, required tier, owned-at-start flag | `IDoorOffer` | Exploration (`DoorDefinition`) | Progression (`TryPurchaseDoor`) |
| Materials required by active letters | `IRequiredMaterialsSource` | Orders | Exploration (population guarantees) |
| Materials obtainable through owned doors | `IObtainableMaterialsSource` (**proposed**; today the caller passes the list to `OrderManager.TryAddOrder`) | Exploration | Orders (letter generation) |
| Realm travel of a character | `IRealmTraveler` | A component on the player prefab | Exploration ([Door_Instances](../Exploration/Door_Instances.md)) |
| Releasing what a leaving player held | `IPlayerBound`, collected by `PlayerBindings` | Every host-side lock or membership (stations, nodes, doors) | Networking (player left) |

Port rules:

- A port is **narrow**: the few members the consumer needs, expressed in Core types and primitives (IDs, value structs). It never exposes a `NetworkBehaviour`, a `SyncVar` or a definition from a higher module.
- A port is **owned by its consumer's need**, not shaped like the implementer's class. If two consumers need different things, they get two ports (Interface Segregation).
- Ports are for crossing module boundaries. Inside a module, classes reference each other directly.
- Before adding a port, check whether an event is enough (§3 flowchart). A port that only returns `void` is an event in disguise.

### Binding a port to its implementer

How the consumer obtains the implementer depends on what kind of object owns the state:

| Implementer | Binding | Example |
| --- | --- | --- |
| Local service (plain C# or root `MonoBehaviour`) | VContainer registration `.As<IPort>()` in the module installer; consumer uses `[Inject]` | `IHostClock`, `PlayerBindings` |
| Networked object in the **same scene**, lower layer | `[SerializeField]` reference to the concrete component | `DimensionalDoor` → `ShopProgressionManager` in the Workshop scene |
| Networked object in **another scene**, or seen only through a port | `Anchor<T>`: an injected, late-bound reference (below) | Realm population reading `IRequiredMaterialsSource` from the workshop's `OrderManager` |

**`Anchor<T>` (Runtime Anchor pattern).** Networked objects are created by PurrNet, so the container cannot hand them out ([Dependency_Injection rule 1](../Core/Dependency_Injection.md#rules)). An anchor is a small container-registered holder that the networked owner fills when it spawns and clears when it despawns. Consumers inject the anchor, not the object.

- The dependency stays visible in an `[Inject]` field; no static access, no `FindObjectOfType`, no `InstanceHandler` lookups for game objects.
- Lifetime is explicit: the anchor is empty outside a session, so stale references to a previous session cannot survive.
- The anchor is not networked state. It holds a local reference to an object that PurrNet spawned on this peer.

---

## 6. Composition Root

All wiring happens in one place per scope. Modules contribute their registrations through installers, so the root never needs a compile-time reference to every module and a module's registrations live next to its code.

```mermaid
flowchart TB
    subgraph ROOT["RootScope prefab (application lifetime)"]
        RS["RootScope : LifetimeScope<br/>Armotheca.Core"]
        I1["NetworkingInstaller"]
        I2["ProgressionInstaller"]
        I3["ExplorationInstaller"]
        I4["OrdersInstaller"]
        I5["UIInstaller"]
        RS --> I1
        RS --> I2
        RS --> I3
        RS --> I4
        RS --> I5
    end
    subgraph REALM["Realm scene (one per realm instance)"]
        RLS["RealmScope : LifetimeScope<br/>Armotheca.Exploration"]
    end
    ROOT -->|parent scope| REALM
    NETOBJ["Networked objects<br/>InjectedNetworkBehaviour"]
    REALM -. "inject in OnEarlySpawn" .-> NETOBJ
    ROOT -. "inject in OnEarlySpawn" .-> NETOBJ
```

- **Installers** are `MonoBehaviour`s on the `RootScope` prefab, one per module that owns root services. `RootScope` holds them as a serialized list and calls each in order. This resolves the "home of `RootScope`" question in [Dependency_Injection](../Core/Dependency_Injection.md#open-technical-questions) without a new module: `RootScope` stays in Core and references no module.
- Rule 7 of [Dependency_Injection](../Core/Dependency_Injection.md#rules) ("registration happens in two places only") still holds in spirit: registrations are reachable only from `RootScope.Configure` and `RealmScope.Configure`, now through installers.
- The prefab's installer list is the readable inventory of what the application is made of.
- No registration is conditional on host or client ([Dependency_Injection rule 3](../Core/Dependency_Injection.md#rules)).

### Reference Code

```csharp
using System;
using UnityEngine;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Core
{
    /// <summary>A module's container registrations. Lives on the RootScope prefab.</summary>
    public abstract class ModuleInstaller : MonoBehaviour, IInstaller
    {
        public abstract void Install(IContainerBuilder builder);
    }

    public sealed class RootScope : LifetimeScope
    {
        [SerializeField] private ModuleInstaller[] installers; // ordered by layer, L0 first

        protected override void Configure(IContainerBuilder builder)
        {
            foreach (ModuleInstaller installer in installers) installer.Install(builder);
        }
    }

    /// <summary>Late-bound reference to an object the container does not create (a spawned networked object).</summary>
    public sealed class Anchor<T> where T : class
    {
        public T Current { get; private set; }
        public bool IsBound => Current != null;

        public event Action<T> OnBound;
        public event Action OnUnbound;

        public void Bind(T owner)
        {
            Debug.Assert(Current == null, $"Anchor<{typeof(T).Name}> is already bound.");
            Current = owner;
            OnBound?.Invoke(owner);
        }

        public void Unbind(T owner)
        {
            if (!ReferenceEquals(Current, owner)) return;
            Current = null;
            OnUnbound?.Invoke();
        }
    }
}
```

```csharp
using Armotheca.Core;
using VContainer;

namespace Armotheca.Orders
{
    public sealed class OrdersInstaller : ModuleInstaller
    {
        public override void Install(IContainerBuilder builder)
        {
            builder.Register<Anchor<IRequiredMaterialsSource>>(Lifetime.Singleton);
        }
    }

    /// <summary>Host-authoritative order book. Fills the anchor while it is spawned.</summary>
    public sealed class OrderManager : InjectedNetworkBehaviour, IRequiredMaterialsSource
    {
        [Inject] private Anchor<IRequiredMaterialsSource> requiredMaterials;

        protected override void OnSpawned(bool asServer)
        {
            if (asServer) requiredMaterials.Bind(this);
        }

        protected override void OnDespawned(bool asServer)
        {
            if (asServer) requiredMaterials.Unbind(this);
        }

        // IRequiredMaterialsSource members and order logic omitted.
    }
}
```

The Exploration consumer injects `Anchor<IRequiredMaterialsSource>` and reads `Current` on the host when it populates a realm; it has no reference to `Armotheca.Orders`.

---

## 7. Enforcement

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

## Testing Notes

- **EditMode:** layer test over `.asmdef` files; static-state test; `Anchor<T>` bind / unbind / double-bind assertion.
- **PlayMode, host + client:** an anchor bound by a workshop object is readable from a realm object's `OnSpawned` on the host; after leaving the session every anchor is unbound.

---

## Open Technical Questions

- `IObtainableMaterialsSource` (§5): add the port to Core, or keep passing the list in from the caller.
- Approve installers as the answer to the `RootScope` home question, then reword rule 7 in [Dependency_Injection](../Core/Dependency_Injection.md#rules).
- Port members in Core are reference code; they are final when the first consumer is implemented.

---
id: Dependency_Injection
type: topic
module: Core
status: Draft
---

# Dependency Injection

> **Module:** [_Core_Module](_Core_Module.md) · **Design:** technical-only (no GDD system) · **Related:** [Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided) · [_Networking_Module](../Networking/_Networking_Module.md) · [Realm_Loading](../Exploration/Realm_Loading.md)

---

## Problem

Behaviours need services that live outside their own scene: an object in a realm scene needs the realm loader, save, audio or input, and a networked object spawned by PurrNet is never built by our code. `[SerializeField]` references cannot cross scenes, and the usual fallbacks (static singletons, `FindObjectOfType`) hide dependencies and make tests hard. **VContainer** (§1 of the Technical Overview) supplies those services; this doc fixes how it is used with PurrNet.

---

## Technical Specifications

### Scopes

| Scope | Where it lives | Lifetime | Registers |
| --- | --- | --- | --- |
| `RootScope` | Prefab set as **Root Lifetime Scope** in `VContainerSettings`; VContainer creates it before the first scene and keeps it across scene loads | Application | App and session services: session/lobby, save, settings, audio, input, [RealmInstanceService](../Exploration/Realm_Loading.md), definition lookups |
| `RealmScope` | One `LifetimeScope` on the root of each realm scene; parent is `RootScope` (automatic when no parent is set) | One realm instance; disposed when the scene unloads | Realm-local objects only: the scene's `RealmInstance`, spawn zones, anchors |

No other scopes. A new scope needs the same review as a new module.

### Rules

1. **Local services only.** The container holds things every peer builds for itself. **Networked state is never injected:** it lives in `SyncVar<T>` / `SyncList<T>` and other networked objects are found through PurrNet (`NetworkID`s, `NetworkIdentity` references in RPCs and SyncVars).
2. **PurrNet's own access stays.** Networking managers and modules are reached through PurrNet (`networkManager.sceneModule`, `tickModule`, `InstanceHandler.GetInstance<T>()`); do not mirror them in the container.
3. **Same registrations on every peer.** Host and clients build identical scopes. Server-only behaviour is guarded inside the service (`isServer`), never by registering different types per peer, or injection fails on clients.
4. **Plain C# first.** Domain logic (order validation, weapon assembly, [DropRoller](_Core_Module.md#shared-types)) takes its inputs as parameters or constructor arguments and never references VContainer.
5. **Field or method injection in Unity objects.** `MonoBehaviour`s and `NetworkBehaviour`s use `[Inject]` fields or an `[Inject]` method; constructor injection is for plain C# services.
6. **Injected fields are not ready in `Awake` / `OnEnable`.** Use them from `OnInjected` / `OnSpawned` (networked) or `Start` (plain, scope-registered).
7. **Registration happens in two places only:** `RootScope.Configure` and `RealmScope.Configure`.
8. **Async entry points** use VContainer's UniTask integration (`IAsyncStartable`), enabled automatically because UniTask is installed.

---

## Architecture & Implementation Approaches

PurrNet instantiates every networked object itself on clients, and on every peer for scene-placed networked objects. The container never constructs them, so injection has to be hooked into PurrNet's spawn lifecycle.

### Approach A: Inject in `OnEarlySpawn` from the object's scene scope

**Key statements**
- Networked components that need services derive from `InjectedNetworkBehaviour`.
- Its sealed `OnEarlySpawn()` injects the component from its scene's scope, then calls `OnInjected`.
- PurrNet calls the parameterless `OnEarlySpawn()` once per spawn (also in host mode) and always before that component's `OnSpawned`.
- Scope choice: the `LifetimeScope` in the object's scene (`RealmScope` in a realm), or `RootScope` if the scene has none.
- PurrNet spawns objects per scene and moves runtime spawns into their scene on clients too, so a mob spawned into a realm is in that realm scene on every peer.
- Ordering limit: PurrNet does not promise that all components of one object finish `OnEarlySpawn` before any of them runs `OnSpawned`.
- A component uses only its **own** injected fields in `OnSpawned`, never another component's.

**Pros**
- One hook covers runtime spawns, scene objects, pooled objects and host mode.
- A component's own `[Inject]` fields are set before its game logic starts.
- Every networked object gets its realm's services.
- No change to PurrNet's pooling.

**Cons**
- Components must derive from `InjectedNetworkBehaviour` and use `OnInjected` instead of `OnEarlySpawn`.
- The base class takes the single inheritance slot of every networked component that needs a service.
- A scope lookup per spawn (cheap at ≤20 mobs; cache by scene handle if profiling says otherwise).

### Approach B: Inject from a scene-loaded hook

**Key statements**
- Whole scenes are injected when PurrNet reports them loaded (`sceneModule.onSceneLoaded`).
- Runtime spawns are injected from a spawn event.

**Pros**
- No base class.
- Plain `MonoBehaviour`s get injected too.

**Cons**
- Two hooks with different timing.
- Injection can land after `OnSpawned` has already run.
- Runtime spawns still need a per-object hook.

### Approach C: No container

**Key statements**
- A composition root in a bootstrap scene builds the services.
- A ScriptableObject holds references to the shared services for other scenes.

**Pros**
- No extra package.
- No base class.

**Cons**
- Recreates scopes, lifetimes and cross-scene wiring by hand as soon as realm scenes need app services.
- This is why VContainer was chosen.

### Approach D: One injector component per networked prefab

**Key statements**
- A `NetworkInjector` component on the prefab root injects every component of the object in its own `OnEarlySpawn`.
- Other networked components stay plain `NetworkBehaviour`s with `[Inject]` fields.
- Scope choice is the same as in Approach A.

**Pros**
- No base class; the inheritance slot stays free.
- One injection call per object instead of one per component.

**Cons**
- PurrNet gives no ordering between components (the limit stated in Approach A), so another component's `OnSpawned` can run before the injector has run.
- A prefab that lacks the component fails only when an injected field is first used.
- Components that need nothing are scanned as well.

### Selected: Approach A

**Key decisions**
- Injection must be complete before a component's own `OnSpawned`; only A guarantees that.
- One mechanism must cover scene objects, runtime spawns, pooled objects and host mode.
- Realm objects must receive realm-scoped services, which needs the per-scene scope lookup.
- The inheritance cost is accepted: behaviour is composed from several components, and networked components need no other base class.
- The per-spawn lookup is handled by caching per scene handle if profiling asks for it, not by changing approach.

---

## Networking

- Injection is purely local and runs on every peer in `OnEarlySpawn`; nothing about the container is replicated.
- **Late join:** a joining client builds `RootScope` at startup and each realm scene's `RealmScope` when PurrNet loads the private scene for it; objects then spawn and inject as usual.
- **Disconnect / despawn:** pooled objects are re-injected on their next spawn (`OnEarlySpawn` runs again), so a pooled object reused in another realm gets that realm's services. A realm unload disposes `RealmScope` and its registered disposables.

---

## Unity C# Reference Code

```csharp
using PurrNet;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Core
{
    /// <summary>Base for networked components that need services. Use OnInjected instead of OnEarlySpawn.</summary>
    public abstract class InjectedNetworkBehaviour : NetworkBehaviour
    {
        protected sealed override void OnEarlySpawn()
        {
            ScopeFor(this).Container.Inject(this);
            OnInjected();
        }

        /// <summary>Runs where OnEarlySpawn would; this component's [Inject] fields are set.</summary>
        protected virtual void OnInjected() { }

        private static LifetimeScope ScopeFor(NetworkBehaviour behaviour)
        {
            // PurrNet places every networked object in its scene on all peers.
            LifetimeScope sceneScope = LifetimeScope.Find<LifetimeScope>(behaviour.gameObject.scene);
            return sceneScope != null
                ? sceneScope
                : VContainerSettings.Instance.GetOrCreateRootLifetimeScopeInstance();
        }
    }
}
```

```csharp
using VContainer;
using VContainer.Unity;
using Armotheca.Exploration;

namespace Armotheca.Core
{
    /// <summary>Root Lifetime Scope prefab referenced by VContainerSettings.</summary>
    public class RootScope : LifetimeScope
    {
        protected override void Configure(IContainerBuilder builder)
        {
            builder.RegisterComponentInHierarchy<RealmInstanceService>();
            // Session, save, settings, audio, input services are registered here as they are built.
        }
    }
}
```

```csharp
using VContainer;
using VContainer.Unity;

namespace Armotheca.Exploration
{
    /// <summary>On the root of every realm scene. Parent defaults to RootScope.</summary>
    public class RealmScope : LifetimeScope
    {
        protected override void Configure(IContainerBuilder builder)
        {
            builder.RegisterComponentInHierarchy<RealmInstance>();
        }
    }
}
```

Consumer, replacing the `[SerializeField] RealmInstanceService` in [Door_Instances](../Exploration/Door_Instances.md):

```csharp
using Armotheca.Core;
using VContainer;

namespace Armotheca.Exploration
{
    public class DoorController : InjectedNetworkBehaviour
    {
        [Inject] private RealmInstanceService realmService;

        protected override void OnSpawned()
        {
            // realmService is set on host and clients.
        }
    }
}
```

Only `InjectedNetworkBehaviour` sits in Core. `RootScope` references every module that registers a service (here `Armotheca.Exploration`), so it cannot live in Core, which depends on no other module; where it goes is an open question below. `RealmScope` belongs to Exploration.

---

## Testing Notes

- **EditMode:** plain C# services and domain logic are built with `new` and fake arguments; no container involved.
- **PlayMode, host + client:** load a realm as a private scene with a `RealmScope`, add the client to it, spawn a scene object and a runtime object into the realm; assert on host and client that both have their `[Inject]` fields set by `OnSpawned`, from `RealmScope`.
- **PlayMode, pooled reuse:** despawn a pooled object and respawn it into another realm scene; assert it was re-injected from the new scope.
- **Registration check:** a test builds `RootScope` and resolves every registered type, so a missing registration fails in CI rather than at spawn time.

---

## Open Technical Questions

- **Home of `RootScope`:** it depends on every module that registers services. Options: a composition-root assembly (`Armotheca.App`, a new module that needs approval and a `_Module_Map` entry), or `RootScope` in Core with each module contributing an `IInstaller` asset assigned in the prefab's inspector so Core keeps no module references. The second option is worked out as the recommended design in [Module_Architecture §6](../Architectures/Module_Architecture.md#6-composition-root).
- Cache scope lookups by scene handle if spawn bursts show up in profiling.
- Exact list of root services once the Networking, Progression (save) and UI modules define them.

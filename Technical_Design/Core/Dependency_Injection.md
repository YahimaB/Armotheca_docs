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

Behaviours need services that live outside their own scene: an object in a realm scene needs the realm loader, save, audio or input, and a networked object spawned by FishNet is never built by our code. `[SerializeField]` references cannot cross scenes, and the usual fallbacks (static singletons, `FindObjectOfType`) hide dependencies and make tests hard. **VContainer** (§1 of the Technical Overview) supplies those services; this doc fixes how it is used with FishNet.

---

## Technical Specifications

### Scopes

| Scope | Where it lives | Lifetime | Registers |
| --- | --- | --- | --- |
| `RootScope` | Prefab set as **Root Lifetime Scope** in `VContainerSettings`; VContainer creates it before the first scene and keeps it across scene loads | Application | App and session services: session/lobby, save, settings, audio, input, [RealmInstanceService](../Exploration/Realm_Loading.md), definition lookups |
| `RealmScope` | One `LifetimeScope` on the root of each realm scene; parent is `RootScope` (automatic when no parent is set) | One realm instance; disposed when the scene unloads | Realm-local objects only: the scene's `RealmInstance`, spawn zones, anchors |

No other scopes. A new scope needs the same review as a new module.

### Rules

1. **Local services only.** The container holds things every peer builds for itself. **Networked state is never injected:** it lives in `SyncVar` / `SyncList` and other networked objects are found through FishNet (object IDs, `NetworkObject` references in RPCs and SyncVars).
2. **FishNet's own registry stays.** Networking managers are still reached through `NetworkManager.GetInstance<T>()` / `RegisterInstance<T>()`; do not mirror them in the container.
3. **Same registrations on every peer.** Host and clients build identical scopes. Server-only behaviour is guarded inside the service (`IsServerStarted`), never by registering different types per peer, or injection fails on clients.
4. **Plain C# first.** Domain logic (order validation, weapon assembly, [DropRoller](_Core_Module.md#shared-types)) takes its inputs as parameters or constructor arguments and never references VContainer.
5. **Field or method injection in Unity objects.** `MonoBehaviour`s and `NetworkBehaviour`s use `[Inject]` fields or an `[Inject]` method; constructor injection is for plain C# services.
6. **Injected fields are not ready in `Awake` / `OnEnable`.** Use them from `OnStartInjected` (networked) or `Start` (plain, scope-registered).
7. **Registration happens in two places only:** `RootScope.Configure` and `RealmScope.Configure`.
8. **Async entry points** use VContainer's UniTask integration (`IAsyncStartable`), enabled automatically because UniTask is installed.

---

## Architecture & Implementation Approaches

FishNet instantiates every networked object itself: on clients for all spawns, and on every peer for scene-placed `NetworkObject`s. The container never constructs them, so injection has to be hooked into FishNet's lifecycle.

### Approach A: Inject in `OnStartNetwork` from the object's scope (Recommended)

Networked components that need services derive from `InjectedNetworkBehaviour`. Its sealed `OnStartNetwork` finds the scope for the object and injects it, then calls `OnStartInjected`. FishNet runs `OnStartNetwork` on **every** behaviour of an object before any `OnStartServer` / `OnStartClient`, and only once in host mode, so all fields are set before game logic starts.

Scope choice:
- **Scene-placed `NetworkObject`s and objects with a parent** are in the correct scene on every peer: they use that scene's `LifetimeScope` (`RealmScope` in a realm), or `RootScope` if the scene has none.
- **Root-level runtime spawns** (mobs, drops) use `RootScope`. On clients FishNet puts these objects in the active scene, not in the realm scene the host spawned them into, so their scene cannot pick the scope reliably. Anything realm-specific they need reaches them as network data (for example a `SyncVar` holding the realm instance ID) and is resolved through `RealmInstanceService`.

- **Pros:** Covers runtime spawns, scene objects, pooled objects and host mode with one hook; no change to FishNet's object pool; realm-scene objects can use realm services.
- **Cons:** Components must derive from `InjectedNetworkBehaviour` and use `OnStartInjected` instead of `OnStartNetwork`; a scope lookup per spawn (cheap at ≤20 mobs; cache by scene handle if profiling says otherwise).

### Approach B: Inject in a custom FishNet object pool

Subclass FishNet's `DefaultObjectPool`, override `RetrieveObject` and call `resolver.InjectGameObject` on newly instantiated objects; assign the pool to the `NetworkManager`.

- **Pros:** No base class; plain `MonoBehaviour`s on networked prefabs get injected too.
- **Cons:** Misses scene-placed `NetworkObject`s (they are not retrieved from the pool); the pool cannot tell which scene an object will end up in on clients, so it only has `RootScope`; depends on `RetrieveObject`'s signature, which has already changed once within FishNet 4.x.

### Approach C: No container

Composition root in a bootstrap scene plus a ScriptableObject holding references to shared services.

- **Pros:** No extra package or base class.
- **Cons:** Recreates scopes, lifetimes and cross-scene wiring by hand as soon as realm scenes need app services; this is why VContainer was chosen.

---

## Networking

- Injection is purely local and runs on every peer in `OnStartNetwork`; nothing about the container is replicated.
- **Late join:** a joining client builds `RootScope` at startup and each realm scene's `RealmScope` when FishNet loads the scene for it; objects then spawn and inject as usual.
- **Disconnect / despawn:** pooled objects are re-injected on their next spawn, so a pooled object reused in another realm gets that realm's services. A realm unload disposes `RealmScope` and its registered disposables.

---

## Unity C# Reference Code

```csharp
using FishNet.Object;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Core
{
    /// <summary>Base for networked components that need services. Use OnStartInjected instead of OnStartNetwork.</summary>
    public abstract class InjectedNetworkBehaviour : NetworkBehaviour
    {
        public sealed override void OnStartNetwork()
        {
            Scopes.For(this).Container.Inject(this);
            OnStartInjected();
        }

        /// <summary>Runs where OnStartNetwork would; [Inject] fields are set.</summary>
        protected virtual void OnStartInjected() { }
    }

    public static class Scopes
    {
        public static LifetimeScope Root =>
            VContainerSettings.Instance.GetOrCreateRootLifetimeScopeInstance();

        public static LifetimeScope For(NetworkBehaviour behaviour)
        {
            // Root-level runtime spawns sit in the active scene on clients, so only
            // scene objects and parented objects can trust their scene.
            bool sceneIsReliable = behaviour.NetworkObject.IsSceneObject || behaviour.transform.parent != null;
            if (!sceneIsReliable)
                return Root;

            LifetimeScope sceneScope = LifetimeScope.Find<LifetimeScope>(behaviour.gameObject.scene);
            return sceneScope != null ? sceneScope : Root;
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

        protected override void OnStartInjected()
        {
            // realmService is set on host and clients.
        }
    }
}
```

Only `InjectedNetworkBehaviour` and `Scopes` sit in Core. `RootScope` references every module that registers a service (here `Armotheca.Exploration`), so it cannot live in Core, which depends on no other module; where it goes is an open question below. `RealmScope` belongs to Exploration.

---

## Testing Notes

- **EditMode:** plain C# services and domain logic are built with `new` and fake arguments; no container involved.
- **PlayMode, host mode:** load a realm scene with a `RealmScope`, spawn a scene object and a root-level runtime object; assert both have their `[Inject]` fields set in `OnStartInjected`, the scene object from `RealmScope`, the runtime object from `RootScope`.
- **PlayMode, pooled reuse:** despawn a pooled object and respawn it under another realm's parent; assert it was re-injected from the new scope.
- **Registration check:** a test builds `RootScope` and resolves every registered type, so a missing registration fails in CI rather than at spawn time.

---

## Open Technical Questions

- **Home of `RootScope`:** it depends on every module that registers services. Options: a composition-root assembly (`Armotheca.App`, a new module that needs approval and a `_Module_Map` entry), or `RootScope` in Core with each module contributing an `IInstaller` asset assigned in the prefab's inspector so Core keeps no module references.
- Cache `Scopes.For` results by scene handle if spawn bursts show up in profiling.
- Exact list of root services once the Networking, Progression (save) and UI modules define them.

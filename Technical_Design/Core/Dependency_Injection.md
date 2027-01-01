---
id: Dependency_Injection
type: topic
module: Core
status: Draft
---

# Dependency Injection

> **Module:** [_Core_Module](_Core_Module.md) · **Design:** technical-only (no GDD system)

**Contents:** [Problem](#problem) · [Technical Specifications](#technical-specifications) ([Scopes](#scopes), [Rules](#rules), [Binding a port to its implementer](#binding-a-port-to-its-implementer)) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

---

## Problem

Behaviours need services that live outside their own scene, and a networked object spawned by PurrNet is never built by our code. `[SerializeField]` references cannot cross scenes, and the usual fallbacks (static singletons, `FindObjectOfType`) hide dependencies and make tests hard. **VContainer** ([Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided)) supplies those services; this doc fixes how it is used with PurrNet.

---

## Technical Specifications

### Scopes

A container per lifetime. Each has one job.

```mermaid
flowchart TB
    ROOT["RootScope<br/>the application"]
    UI["UiScope<br/>interface outside of the game"]
    SES["SessionScope<br/>the team's shared game"]
    ME["LocalPlayerScope<br/>what only this player perceives"]
    GUI["GameUiScope<br/>in-game interface"]
    ROOT --> UI
    ROOT --> SES
    SES --> ME
    ME --> GUI
    UI -. "creates it, hands over what both share" .-> GUI
```

| Scope | Where it lives | Lifetime | Holds | Filled by |
| --- | --- | --- | --- | --- |
| `RootScope` | The prefab `PF_RootScope`, set as **Root Lifetime Scope** in `VContainerSettings`; created before the first scene ([Application_Architecture §2](../Architectures/Application_Architecture.md#2-boot-sequence)) | Application | The network, local settings, input and key bindings, the item catalog, the camera, what decides whether a session exists, and the [anchors](#binding-a-port-to-its-implementer) of the shorter scopes | `CoreInstaller`, `NetworkingInstaller`, `MovementInstaller` |
| `UiScope` | The prefab `PF_UI_Root`, inside `PF_RootScope` | Application | Navigation, the notice, hosting and joining, the lobby search; it injects the menu screens | `UiInstaller` |
| `SessionScope` | Root object of the `Workshop` scene | The session: the scene is loaded when the game starts and unloaded on leaving | Services that must start anew with every game, the settings of the session's rules, how an item is shown, and what moves items: the transfer, the clock of the inventories, the scene inventory and the list of the players' inventories; the letters and the treasury; the stations that stand, the building floor and what builds on it | `CoreSessionInstaller` and the `<Module>SessionInstaller`s of the modules that are back, ordered by layer |
| `LocalPlayerScope` | The child `Local_Player_Scope` of the character prefab `PF_Player`; opened for the local player's own character only | That character | The own character's `NetworkPlayer` and `PlayerInventory`, and what only the local player does: `PlayerSteering`, `PlayerInteractor`, `PiecePlacer` with what the player could pay | `MovementPlayerInstaller`, `InteractionPlayerInstaller`, `InventoryPlayerInstaller`, `BuildingPlayerInstaller`, and the `<Module>PlayerInstaller`s of the modules that return |
| `GameUiScope` | The prefab `PF_UI_Game`, created by `GameUiOpener` in `UiScope` when `LocalPlayerScope` opens, and removed when it closes | That character | The screens a running game opens, what their parts share (the selected slot, the selected and the pinned letter) and the messages; it injects the HUD and the in-game screens | `GameUiInstaller` |

**`LocalPlayerScope` opens by hand,** because whose character it sits on is known only after the character has appeared. `NetworkPlayer` opens it when its character becomes the local player's and closes it when it ceases to be ([_Movement_Module › The Player Character](../Movement/_Movement_Module.md#the-player-character)):

- `Open()` builds it as a child of the scope of the character's scene and binds its anchor.
- `Close()` unbinds the anchor first, so that whatever follows the anchor closes before it, and then disposes the container without destroying the character. Destroying the character closes it too.
- Opening an open scope or closing a closed one does nothing.

**Visibility follows the tree.** A container resolves from itself and its ancestors. It never sees its children or siblings. So the session may ask for anything of the application, the application cannot ask for the session, and the interface may ask for anything in the game while the game cannot ask for the interface. When something below has to reach up:

- **It only notifies:** it raises a C# event and the higher side subscribes.
- **It needs an answer:** an ancestor holds an [`Anchor<T>`](#binding-a-port-to-its-implementer) that the lower side fills.

**`GameUiScope` is a child of the player, not of `UiScope`:** how it is created and what it is handed is in [_UI_Module › Containers](../UI/_UI_Module.md#containers).

**There is no scope for** the lobby (it decides whether a session exists, so it lives in root) or per module (assemblies already separate modules; scopes separate lifetimes).

A new scope needs the owner's approval, as [a new module](../Architectures/Module_Architecture.md#adding-a-module) does.

### Rules

1. **No spawned objects.** The container holds local services and objects that are **placed in the scene or on the prefab of the scope**. They are registered with `RegisterInstance`: the container hands them out but neither creates, injects nor disposes them. One that has `[Inject]` fields of its own is registered with `RegisterComponent`, which injects it as well (`JoinHandshake`). Objects spawned at runtime are never registered; they are found through whoever owns them. `SyncVar<T>` / `SyncList<T>` values are never registered either.
2. **PurrNet's own access stays.** Its modules are reached through the network manager (`sceneModule`, `tickModule`, `GetModule<T>`); they are not mirrored in the container. The network manager itself is registered, once, by `CoreInstaller`.
3. **Same registrations on every peer.** Host and clients build identical scopes. Host-only behaviour is guarded inside the service (`isServer`), never by registering different types per peer, or injection fails on clients.
4. **Plain C# first.** Domain logic takes its inputs as parameters or constructor arguments and never references VContainer: `LobbyRoster` is created with `new`.
5. **Private `[Inject]` fields everywhere:** `[Inject] private NetworkSettings _settings;`, in Unity objects and in plain C# services alike. No constructor and no method injection. A service that has work to do once its fields are set implements `IInitializable`, `IStartable` or `IAsyncStartable` and is registered with `RegisterEntryPoint`. Constructors with arguments stay for objects the code creates itself with `new`.
6. **Injected fields are not ready in `Awake` / `OnEnable`** of objects in the world. A networked component may use them from `OnInjected` on, a view from `OnReady` on (`AbstractInjectedView`). An `Update` of a networked component can run before its first spawn, so it checks the field. Which method of a networked component holds a piece of set-up depends on who does it:
   - **Every peer:** PurrNet's parameterless `OnSpawned()`, which runs once per spawn, on a host as well. `OnSpawned(bool asServer)` is sealed in the base class.
   - **The host only:** `OnHostSpawned`.
   - **The local player only:** not in a networked component. A service in `LocalPlayerScope` exists for the own character alone (`PlayerSteering`, `PlayerInteractor`). Only what opens that scope asks `OnOwnerChanged(oldOwner, newOwner, asServer)`, behind the check `!asServer && isOwner`. When `OnInjected` runs the owner is not known yet, and an object can change its owner later.
7. **Registration happens in installers only.** One `AbstractModuleInstaller` per module and scope, listed on the scope's prefab or scene and ordered by layer, so a module's registrations live next to its code and a scope in Core never references a module. All steps: [Adding a Module](../Architectures/Module_Architecture.md#adding-a-module).
8. **Async entry points** use VContainer's UniTask integration (`IAsyncStartable`), enabled automatically because UniTask is installed. `AppFlow` is one.
9. **Put a registration in the shortest-lived scope that covers all its users.** A service that has to clear itself between sessions is in the wrong scope.
10. **Subscribe in `Start`, unsubscribe in `Dispose`.** Whatever a service of a shorter scope subscribes to may outlive it. The container calls `Dispose` when the scope closes: `LeaseReleaser` leaves `SessionService.OnPlayerLeaving` this way when the session ends.

### Binding a port to its implementer

How the consumer of a [port](../Architectures/Module_Architecture.md#5-ports), or of any other object, obtains it depends on what kind of object owns the state:

| Implementer | Binding | Built example |
| --- | --- | --- |
| Local service (plain C#) | VContainer registration `.As<IPort>()` in the module installer; consumer uses `[Inject]` | `IHostClock`, `ILobbyProvider` |
| Object **placed on the prefab or in the scene of a scope** | `RegisterInstance(component)` in that scope, or `RegisterComponent(component)` when the object has injected fields itself; consumers in the scope or below it inject it | The `NetworkManager`, `JoinHandshake` and `ThirdPersonCamera` on `PF_RootScope`; the `NetworkPlayer` on the prefab of `LocalPlayerScope` |
| Something with a **shorter lifetime** than the consumer | `Anchor<T>`: an injected, late-bound reference (below) | `Scopes.Session` reads `Anchor<SessionScope>` |
| Networked object **spawned at runtime** | Never registered. Ask its owner | A player's inventory: a target asks `PlayerInventories`, where every one adds itself when it spawns ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)) |

**`Anchor<T>` (Runtime Anchor pattern).** A small holder registered in an ancestor scope. The shorter-lived object binds itself when it appears and unbinds when it goes. Consumers inject the anchor, not the object. There are two, both in `RootScope`: `Anchor<SessionScope>` (finds the parent of a player scope, and the container of pooled objects) and `Anchor<LocalPlayerScope>` (for whoever needs the own character). A new one is a sign that the consumer may sit in too long-lived a scope; check that first.

- The dependency stays visible in an `[Inject]` field; no static access, no `FindObjectOfType`.
- Lifetime is explicit: the anchor is empty while its object does not exist, so stale references to a previous session cannot survive.

---

## Architecture & Implementation Approaches

PurrNet instantiates every networked object itself on clients, and on every peer for scene-placed networked objects. The container never constructs them, so injection has to be hooked into PurrNet's spawn lifecycle.

### Selected: Approach A — Inject in `OnEarlySpawn` from the object's scene scope

**Key statements**
- Networked components that need services derive from `AbstractInjectedNetworkBehaviour`.
- Its sealed `OnEarlySpawn()` injects the component from its scene's scope, then those of its network modules that derive from `AbstractInjectedNetworkModule`, then calls `OnInjected`. So a module such as `NetworkInventory` has its own `[Inject]` fields, and its owner hands nothing on. A module inside a module is found too: PurrNet lists them all with the component, anew on every spawn. It takes every field of a module type for a module of the one that has the field, so a module that uses one which is not its own gets it through a function.
- PurrNet calls the parameterless `OnEarlySpawn()` once per spawn (also in host mode) and always before that component's `OnSpawned`.
- Scope choice (`Scopes.For`): the `AbstractSceneScope` of the object's scene; the running session's scope for a pooled object that PurrNet wakes outside of any scene; `RootScope` in the menus.
- `Scopes` is a static lookup, and only for what the container cannot build: spawned and scene objects. A service injects what it needs. `Scopes.Session` is null in the menus.
- Ordering limit: PurrNet does not promise that all components of one object finish `OnEarlySpawn` before any of them runs `OnSpawned`.
- A component uses only its **own** injected fields in `OnSpawned`, never another component's.
- The base class also gives the host its hooks: `OnHostSpawned` and `OnHostDespawned`, `HostTick(tick)` between `StartHostTick` and `StopHostTick`, which the base of the modules has too, and the registration of an `IPlayerBound` with `PlayerBindings` ([_Core_Module › Leases](_Core_Module.md#leases)).

**Key decisions**
- Injection must be complete before a component's own `OnSpawned`; only A guarantees that.
- One mechanism must cover scene objects, runtime spawns, pooled objects and host mode.
- Objects of a scene with its own scope must receive that scope's services, which needs the per-scene lookup.
- The inheritance cost is accepted: behaviour is composed from several components, and networked components need no other base class.
- The per-spawn scope lookup is accepted; if profiling asks for it, it is cached per scene handle, not replaced by another approach.

### Rejected

- **Approach B — Inject from a scene-loaded hook:** injection can land after `OnSpawned` has already run, and runtime spawns still need a hook per object.
- **Approach C — No container:** scopes, lifetimes and cross-scene wiring are recreated by hand as soon as a second scene needs application services.
- **Approach D — One injector component per networked prefab:** PurrNet gives no ordering between components, so another component's `OnSpawned` can run before the injector has run.

---

## Networking

- Injection is purely local and runs on every peer in `OnEarlySpawn`; nothing about the container is replicated.
- **Late join:** a joining client builds `RootScope` at startup and `SessionScope` when PurrNet loads the session scene. The scope sits on a scene object and runs before every other `Awake`, so objects then spawn and inject as usual.
- **Disconnect / despawn:** pooled objects are re-injected on their next spawn (`OnEarlySpawn` runs again). Unloading the scene disposes its scope; the next session starts with new services.

---

## Unity C# Reference Code

The bases other modules derive from, the anchor and one installer, as they are built. `NetworkPlayer` in Movement is the first networked component derived from `AbstractInjectedNetworkBehaviour`, and `PlayerNameMarker` in UI the first view derived from `AbstractInjectedView`.

The bases of installers and containers:

```csharp
// Core/Runtime/AbstractModuleInstaller.cs
using UnityEngine;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Core
{
    /// <summary>What one module registers in one container. Sits beside the AbstractModuleScope that lists it.</summary>
    public abstract class AbstractModuleInstaller : MonoBehaviour, IInstaller
    {
        public abstract void Install(IContainerBuilder builder);
    }
}
```

```csharp
// Core/Runtime/AbstractModuleScope.cs
using UnityEngine;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Core
{
    /// <summary>A container whose content is the list of module installers on its prefab or scene. Knows no module itself.</summary>
    public abstract class AbstractModuleScope : LifetimeScope
    {
        [SerializeField] [Tooltip("Ordered by layer, L0 first.")]
        private AbstractModuleInstaller[] _installers = { };

        protected override void Configure(IContainerBuilder builder)
        {
            InstallModules(builder);
        }

        /// <summary>Registers what the listed installers hold, without building the container.</summary>
        public void InstallModules(IContainerBuilder builder)
        {
            foreach (var installer in _installers)
            {
                installer.Install(builder);
            }
        }
    }
}
```

```csharp
// Core/Runtime/AbstractSceneScope.cs
namespace Armotheca.Core
{
    /// <summary>The container of a scene. Objects spawned or placed in that scene are injected from it.</summary>
    public abstract class AbstractSceneScope : AbstractModuleScope
    {
    }
}
```

How a module registers, with Networking's root installer as the example: a settings asset, a component placed on the prefab, plain services, and entry points: behind a contract, as themselves, or on their own when nobody injects them (`LobbyAdvertiser`):

```csharp
// Networking/NetworkingInstaller.cs
using Armotheca.Core;
using UnityEngine;
using VContainer;
using VContainer.Unity;

namespace Armotheca.Networking
{
    /// <summary>Root: how a session is found, started and left.</summary>
    public sealed class NetworkingInstaller : AbstractModuleInstaller
    {
        [SerializeField] private NetworkSettings _settings;
        [SerializeField] private JoinHandshake _handshake;

        public override void Install(IContainerBuilder builder)
        {
            builder.RegisterInstance(_settings);
            builder.RegisterComponent(_handshake);
            builder.Register<PlayerKeys>(Lifetime.Singleton).As<IPlayerKeys>().AsSelf();
            builder.Register<LobbyService>(Lifetime.Singleton);
            builder.RegisterEntryPoint<LanLobbyProvider>().As<ILobbyProvider>();
            builder.Register<NetworkConnection>(Lifetime.Singleton);
            builder.RegisterEntryPoint<SessionService>().AsSelf();
            builder.RegisterEntryPoint<LobbyAdvertiser>();
            builder.Register<DevelopmentStart>(Lifetime.Singleton);
            builder.RegisterEntryPoint<AppFlow>().AsSelf();
        }
    }
}
```

The late-bound reference:

```csharp
// Core/Domain/Anchor.cs
using System;
using UnityEngine;

namespace Armotheca.Core
{
    /// <summary>Late-bound reference to something that appears and disappears while its holder lives on, such as a container of a shorter lifetime.</summary>
    public sealed class Anchor<T> where T : class
    {
        public event Action<T> OnBound;
        public event Action OnUnbound;

        public T Current { get; private set; }
        public bool IsBound => Current != null;

        public void Bind(T owner)
        {
            Debug.Assert(Current == null, $"Anchor<{typeof(T).Name}> is already bound.");
            Current = owner;
            OnBound?.Invoke(owner);
        }

        public void Unbind(T owner)
        {
            if (!ReferenceEquals(Current, owner))
            {
                return;
            }

            Current = null;
            OnUnbound?.Invoke();
        }
    }
}
```

The bases of what the container cannot build:

```csharp
// Core/Runtime/AbstractInjectedNetworkBehaviour.cs
using PurrNet;
using VContainer;

namespace Armotheca.Core
{
    /// <summary>
    /// Base for networked components that need services. Use OnInjected instead of OnEarlySpawn, and OnHostSpawned and
    /// OnHostDespawned for what only the host does.
    /// Its modules that are an AbstractInjectedNetworkModule are injected with it.
    /// Components that simulate on the host override HostTick and call StartHostTick while they have work. An IPlayerBound
    /// is released when a player leaves; it only has to implement the interface.
    /// </summary>
    public abstract class AbstractInjectedNetworkBehaviour : NetworkBehaviour
    {
        /// <summary>
        /// This is the local player's own object and the host can hear of it. Ask before every RPC to the host: while a session ends
        /// the object may live on for some frames, and PurrNet logs an error for an RPC it cannot send.
        /// </summary>
        protected bool CanSendIntent => isClient && isOwner;

        private readonly HostTicker _hostTicker = new();

        private PlayerBindings _playerBindings; // host, while spawned and only for an IPlayerBound

        protected sealed override void OnEarlySpawn()
        {
            var container = Scopes.For(gameObject).Container;
            container.Inject(this);
            foreach (var module in modules) // PurrNet lists them anew on every spawn, before it calls this
            {
                if (module is AbstractInjectedNetworkModule)
                {
                    container.Inject(module);
                }
            }

            if (networkManager.isServer && this is IPlayerBound bound)
            {
                _playerBindings = container.Resolve<PlayerBindings>();
                _playerBindings.Register(bound);
            }

            OnInjected();
        }

        /// <summary>Runs where OnEarlySpawn would; the [Inject] fields of this component and of its modules are set.</summary>
        protected virtual void OnInjected()
        {
        }

        protected sealed override void OnSpawned(bool asServer)
        {
            if (asServer)
            {
                OnHostSpawned();
            }
        }

        protected virtual void OnHostSpawned()
        {
        }

        /// <summary>Called on the host once per network tick while StartHostTick is active.</summary>
        protected virtual void HostTick(uint tick)
        {
        }

        protected override void OnDespawned(bool asServer)
        {
            base.OnDespawned(asServer);
            if (!asServer)
            {
                return;
            }

            StopHostTick();
            _playerBindings?.Unregister((IPlayerBound)this);
            _playerBindings = null;
            OnHostDespawned();
        }

        protected virtual void OnHostDespawned()
        {
        }

        protected override void OnDestroy()
        {
            StopHostTick();
            base.OnDestroy();
        }

        // ---------- Host tick ----------

        protected void StartHostTick()
        {
            if (isServer)
            {
                _hostTicker.Start(networkManager, HostTick);
            }
        }

        protected void StopHostTick()
        {
            _hostTicker.Stop();
        }
    }
}
```

```csharp
// Core/Runtime/AbstractInjectedNetworkModule.cs
using PurrNet;

namespace Armotheca.Core
{
    /// <summary>
    /// Base for network modules that need services. The AbstractInjectedNetworkBehaviour that declares one as a readonly field injects it on
    /// every spawn, before its own OnInjected. A module that is not of this base is left alone, as those of PurrNet are.
    /// OnHostSpawned, OnHostDespawned and the host tick are as in AbstractInjectedNetworkBehaviour; each comes after that of the component.
    /// PurrNet takes every field of a module type for a module of the one that has the field: a module that uses another one which is not
    /// its own must not keep it in such a field.
    /// </summary>
    public abstract class AbstractInjectedNetworkModule : NetworkModule
    {
        private readonly HostTicker _hostTicker = new();

        public sealed override void OnSpawn(bool asServer)
        {
            if (asServer)
            {
                OnHostSpawned();
            }
        }

        protected virtual void OnHostSpawned()
        {
        }

        /// <summary>Called on the host once per network tick while StartHostTick is active.</summary>
        protected virtual void HostTick(uint tick)
        {
        }

        public sealed override void OnDespawned(bool asServer)
        {
            if (asServer)
            {
                StopHostTick();
                OnHostDespawned();
            }
        }

        protected virtual void OnHostDespawned()
        {
        }

        // ---------- Host tick ----------

        protected void StartHostTick()
        {
            if (isServer)
            {
                _hostTicker.Start(networkManager, HostTick);
            }
        }

        protected void StopHostTick()
        {
            _hostTicker.Stop();
        }
    }
}
```

```csharp
// Core/Runtime/AbstractInjectedView.cs
using UnityEngine;

namespace Armotheca.Core
{
    /// <summary>Base of presentation components that need services but nothing from the network. Injected before OnReady.</summary>
    public abstract class AbstractInjectedView : MonoBehaviour
    {
        protected void Awake()
        {
            Scopes.For(gameObject).Container.Inject(this);
            OnReady();
        }

        protected virtual void OnReady()
        {
        }
    }
}
```

The other files of this topic, with their path from `Assets/_Project/Scripts`. The rest of Core is in [_Core_Module](_Core_Module.md#unity-c-reference-code).

| File | What it holds |
| --- | --- |
| `Core/Runtime/RootScope.cs` | The container of the application; adds nothing to its base |
| `Core/Runtime/SessionScope.cs` | The container of the session; binds itself to its anchor while its scene is loaded |
| `Core/Runtime/LocalPlayerScope.cs` | The container of the local player's character, with `Open` and `Close` |
| `Core/Runtime/Scopes.cs` | Finds the container an object belongs to (`Scopes.For`) and the running session's (`Scopes.Session`) |
| `Core/Runtime/HostTicker.cs` | The subscription to the network tick on the host, for the two networked bases |
| `Core/Runtime/Bootstrap.cs` | Builds the root scope before the first scene loads |

---

## Testing Notes

- **EditMode (`AnchorTests`):** an anchor holds what is bound, tells its listeners, and is unbound only by its owner.
- **EditMode (`RegistrationTests`):** the installers of `PF_RootScope`, of the session scene, of `PF_Player` and of the two UI prefabs together register everything that a registered class or a component of those places injects, and no two services need each other. It is checked twice: for the application with its menus, and for the game without the menus' container, which catches a component of the game that asks for something only the menus have. Every installer component is in the `_installers` list of its scope.
- **EditMode (`ContentTests`):** game code contains no scene searches.
- **PlayMode (`ContainerTests`):** in a hosted session every registration of the four scopes that exist then resolves; the session sees the application and the application does not see the session; the game's interface sees the game, shares one navigator with the menus, and neither the application nor the session knows the interface; leaving closes the session's scope and unbinds the anchors, and the next session gets new services.
- **PlayMode, how a test runs (`HostedGame`):** a test is a `Task`, not a coroutine: the test runner abandons a coroutine at the first error in the log and starts the next test beside a session that still runs. `HostedGame.Play` hosts, runs the test and always tears the session down.
- **PlayMode (`PlayerTests`, `TwoPlayerTests`):** a spawned character is injected, the local player's scope opens on its own character and on no teammate's, and it closes when the session is left ([_Movement_Module › Testing Notes](../Movement/_Movement_Module.md#testing-notes)).
- **Not tested:** the double-bind assertion of `Anchor<T>`. The host hooks and the host tick of the two networked bases are tested through the components that use them ([_Interaction_Module › Testing Notes](../Interaction/_Interaction_Module.md#testing-notes)).

---

## Waits for Later Steps

- **`RealmScope`:** with Exploration.
- **Everything else `SessionScope` holds on `master`** (the workshop's managers): with its system.

---

## Open Technical Questions

- Cache scope lookups by scene handle if spawn bursts show up in profiling.

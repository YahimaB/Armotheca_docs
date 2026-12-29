---
id: Dependency_Injection
type: topic
module: Core
status: Draft
---

# Dependency Injection

> **Module:** [_Core_Module](_Core_Module.md) · **Design:** technical-only (no GDD system)

**Contents:** [Problem](#problem) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

---

## Problem

Behaviours need services that live outside their own scene: an object in a realm scene needs the realm loader, save, audio or input, and a networked object spawned by PurrNet is never built by our code. `[SerializeField]` references cannot cross scenes, and the usual fallbacks (static singletons, `FindObjectOfType`) hide dependencies and make tests hard. **VContainer** ([Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided)) supplies those services; this doc fixes how it is used with PurrNet.

---

## Technical Specifications

### Scopes

Six containers. Each has one job and one lifetime.

```mermaid
flowchart TB
    ROOT["RootScope<br/>the application"]
    UI["UiScope<br/>interface outside of the game"]
    SES["SessionScope<br/>the team's shared game"]
    REALM["RealmScope<br/>one expedition"]
    ME["LocalPlayerScope<br/>what only this player perceives"]
    GUI["GameUiScope<br/>in-game interface"]
    ROOT --> UI
    ROOT --> SES
    SES --> REALM
    SES --> ME
    ME --> GUI
    UI -. "creates it, hands over UiNavigator" .-> GUI
```

| Scope | Module | Where it lives | Lifetime | Holds | Filled by |
| --- | --- | --- | --- | --- | --- |
| `RootScope` | Core | Prefab set as **Root Lifetime Scope** in `VContainerSettings`; VContainer creates it before the first scene | Application | Network manager, session and lobby services, `AppFlow`, settings, input, camera, playback of sounds and music, `SaveStore` (the save file) | `<Module>Installer` of Core, Networking, Movement, Progression, Feedback |
| `UiScope` | UI | On the UI root prefab, inside the root prefab | Application | `UiNavigator`, `NoticeService`, hosting and joining, the lobby search; injects the menu screens | `UiInstaller` |
| `SessionScope` | Core | Root object of the `Workshop` scene, and of each lab scene ([Test_Labs](../Automation/Test_Labs.md)) | The session: the scene is loaded on entering the workshop and unloaded on leaving | Host clock, leases, game data, the workshop's managers (orders, progression, research, pedestal, ritual, orbs), `RecipeBook`, `InventoryTransfer`, `InventoryClock`, `SceneInventoryDirectory`, the hall's `SceneInventory`, `BurstService`, `ExpeditionCounter`, player, door, realm, floor and place lists, realm loading, `SessionSave` | `<Module>SessionInstaller` of Core, Networking, Inventory, Interaction, Crafting, Combat, Progression, Processing, Orders, Automation, Market, Exploration, Endgame |
| `RealmScope` | Exploration | Root object of every realm scene | One realm instance: up to four on the host, one on a client | `RealmLayout`, the realm's `SceneInventory`, `MobDirector`, `HordeSystem`, `TargetField`, `HitResolver`, `RigRegister`, `RealmState` (seed, random streams, challenge, expedition number, players inside) | Itself |
| `LocalPlayerScope` | Core | Child of the character prefab; opened for the local player's own character only | That character | Its `NetworkPlayer`, `PlayerInventory` (weapon slots and backpack), `PlayerInteractor`, `PlayerVitals`; the place they stand in, the music for it, announcement sounds, `ViewSwitch`, `BuildPlan` | `<Module>PlayerInstaller` of Inventory, Movement, Interaction, Combat, Exploration, Feedback |
| `GameUiScope` | UI | On the in-game UI prefab, created by `GameUiOpener` in `UiScope` when `LocalPlayerScope` opens | Same as its parent | `LetterSelection`, `PlayerSurroundings`, `GameScreens`, the announcers and the `MessageFeed` they fill, so waiting messages end with the game; injects the HUD, the message toast and the in-game screens | `GameUiOpener`, which creates it |

**Visibility follows the tree.** A container resolves from itself and its ancestors. It never sees its children or siblings. So the interface may ask for anything in the game, and the game cannot ask for the interface. When something below has to reach up:

- **It only notifies:** it raises a C# event and the higher side subscribes.
- **It needs an answer:** it declares a port in Core, and an ancestor holds an [`Anchor<T>`](#binding-a-port-to-its-implementer) that the higher side fills.

**`GameUiScope` is a child of the player, not of `UiScope`,** because a container has one parent and this one needs the game. `UiScope` creates it and passes the one object both share, `UiNavigator`.

**There is no scope for** the lobby (it decides whether a session exists, so it lives in root), for teammates' characters (a character is one prefab whose parts reference each other), or per module (assemblies already separate modules; scopes separate lifetimes).

A new scope needs the same review as a new module.

**Where the types of the [Inventory module](../Inventory/_Inventory_Module.md) go:**

- **`InventoryTransfer` and `InventoryClock`** are in `SessionScope`: every inventory of the session uses the same two, in the workshop as well as in a realm.
- **`SceneInventoryDirectory`** is in `SessionScope`. It gives the scene inventory a position lies in, whether that is the hall, a void room or a realm.
- **`SceneInventory`** is registered twice, for the hall in `SessionScope` and for a realm in `RealmScope`. The nearest scope answers first, so an object in a realm gets the scene inventory of its realm.
- **A void room has a `SceneInventory` but no scope,** so injection there gives the hall's. Whatever can stand in a void room, such as a station or a store, asks `SceneInventoryDirectory` instead.
- **Every other inventory** (of a mob, a node, a station, a store, a pixie or a nixie) is never registered. It is a part of its owner's prefab, and whoever wants it asks the owner.
- **`PlayerInventory`** is registered for the own character only, so the interface below `LocalPlayerScope` reads the own backpack. On the host, a teammate's is reached through the character.
- **`PlayerInventory` does not inject a `SceneInventory`.** A character is injected once and then travels between scenes, so it asks `SceneInventoryDirectory` at the moment it drops something ([_Inventory_Module › The Scene Inventory](../Inventory/_Inventory_Module.md#the-scene-inventory)).

### Rules

1. **No spawned objects.** The container holds local services and objects that are **placed in the scene or on the prefab of the scope**: the workshop's managers in `SessionScope`, a realm's director in `RealmScope`, the own character in `LocalPlayerScope`. PurrNet keeps these instances, so a reference to them is valid for the whole life of the scope. They are registered with `RegisterInstance`: the container hands them out but neither creates, injects nor disposes them. Objects spawned at runtime (mobs, nodes, drops, teammates) are never registered; they are found through their director, a directory or PurrNet. `SyncVar<T>` / `SyncList<T>` values are never registered either.
2. **PurrNet's own access stays.** Networking managers and modules are reached through PurrNet (`networkManager.sceneModule`, `tickModule`, `InstanceHandler.GetInstance<T>()`); do not mirror them in the container.
3. **Same registrations on every peer.** Host and clients build identical scopes. Server-only behaviour is guarded inside the service (`isServer`), never by registering different types per peer, or injection fails on clients. State only the host has is an object that stays empty on clients (`RealmState`).
4. **Plain C# first.** Domain logic (order validation, weapon assembly, [DropRoller](_Core_Module.md#shared-types)) takes its inputs as parameters or constructor arguments and never references VContainer.
5. **Private `[Inject]` fields everywhere:** `[Inject] private OrderManager _orders;`, in Unity objects and in plain C# services alike. No constructor and no method injection. A service that has work to do once its fields are set implements `IInitializable` (runs while the container is built) or `IStartable` and is registered with `RegisterEntryPoint`. Constructors with arguments stay for objects the code creates itself with `new` (`Expedition`, `MobStrike`, `GameplayInput`).
6. **Injected fields are not ready in `Awake` / `OnEnable`** of objects in the world. Use them from `OnInjected` / `OnSpawned`, or `OnHostSpawned` for what only the host does (networked) or `OnReady` (`AbstractInjectedView`). An `Update` of a networked component can run before its first spawn, so it checks the field. On UI prefabs they are ready: the container sits on the root (`AbstractUiScope`) and fills everything below it first.
7. **Registration happens in installers only.** One `AbstractModuleInstaller` per module and scope, listed on the scope's prefab or scene and ordered by layer, so a module's registrations live next to its code and a scope in Core never references a module. `RealmScope` and `GameUiScope` are the exceptions (table above). In the build the lists are written by **Armotheca › Generate › Rebuild Greybox**; change them in `Scripts/Editor/Greybox`.
8. **Async entry points** use VContainer's UniTask integration (`IAsyncStartable`), enabled automatically because UniTask is installed.
9. **Put a registration in the shortest-lived scope that covers all its users.** A service that has to clear itself between sessions is in the wrong scope.
10. **Subscribe in `Start`, unsubscribe in `Dispose`.** Whatever a service of a shorter scope subscribes to may outlive it. The container calls `Dispose` when the scope closes. UI components subscribe in `OnEnable` and unsubscribe in `OnDisable` instead.

### Binding a port to its implementer

How the consumer of a [port](../Architectures/Module_Architecture.md#5-ports), or of any other object, obtains it depends on what kind of object owns the state:

| Implementer | Binding | Example |
| --- | --- | --- |
| Local service (plain C# or root `MonoBehaviour`) | VContainer registration `.As<IPort>()` in the module installer; consumer uses `[Inject]` | `IHostClock`, `IItemPresenter` |
| Networked object **placed in the scene of a scope** | `RegisterInstance(component).AsSelf().As<IPort>()` in that scope; consumers in the scope or below it inject it | Realm population injects `IRequiredMaterialsSource` and gets the workshop's `OrderManager` |
| Networked object in the **same scene**, lower layer, needed before the consumer has spawned | `[SerializeField]` reference to the concrete component | `DimensionalDoor` → `ShopProgressionManager`: the door's marker asks for the price from the first frame |
| Something with a **shorter lifetime** than the consumer | `Anchor<T>`: an injected, late-bound reference (below) | `GameUiOpener` in `UiScope` waits for the `LocalPlayerScope` |
| Networked object **spawned at runtime** | Never registered. Ask its owner: a director, a directory, a door | Mobs through `HordeSystem` and `MobDirector.Alive`, stations and stores through their `BuildFloor`, an inventory through its owner, a `WorldItem` through the `SceneInventory` of its scene, characters through `PlayerDirectory` |

**`Anchor<T>` (Runtime Anchor pattern).** A small holder registered in an ancestor scope. The shorter-lived object binds itself when it appears and unbinds when it goes. Consumers inject the anchor, not the object. There are two, both in `RootScope`: `Anchor<SessionScope>` (finds the parent of realm and player scopes, and the container of pooled objects) and `Anchor<LocalPlayerScope>` (opens the in-game interface). A new one is a sign that the consumer may sit in too long-lived a scope; check that first.

- The dependency stays visible in an `[Inject]` field; no static access, no `FindObjectOfType`, no `InstanceHandler` lookups for game objects.
- Lifetime is explicit: the anchor is empty while its object does not exist, so stale references to a previous session cannot survive.

---

## Architecture & Implementation Approaches

PurrNet instantiates every networked object itself on clients, and on every peer for scene-placed networked objects. The container never constructs them, so injection has to be hooked into PurrNet's spawn lifecycle.

### Selected: Approach A — Inject in `OnEarlySpawn` from the object's scene scope

**Key statements**
- Networked components that need services derive from `AbstractInjectedNetworkBehaviour`.
- Its sealed `OnEarlySpawn()` injects the component from its scene's scope, then calls `OnInjected`.
- PurrNet calls the parameterless `OnEarlySpawn()` once per spawn (also in host mode) and always before that component's `OnSpawned`.
- Scope choice: the `AbstractSceneScope` of the object's scene (`SessionScope` in the workshop, `RealmScope` in a realm); the running session's scope for a pooled object that PurrNet wakes outside of any scene; `RootScope` in the menus.
- PurrNet spawns objects per scene and moves runtime spawns into their scene on clients too, so a mob spawned into a realm is in that realm scene on every peer.
- Ordering limit: PurrNet does not promise that all components of one object finish `OnEarlySpawn` before any of them runs `OnSpawned`.
- A component uses only its **own** injected fields in `OnSpawned`, never another component's.

**Key decisions**
- Injection must be complete before a component's own `OnSpawned`; only A guarantees that.
- One mechanism must cover scene objects, runtime spawns, pooled objects and host mode.
- Realm objects must receive realm-scoped services, which needs the per-scene scope lookup.
- The inheritance cost is accepted: behaviour is composed from several components, and networked components need no other base class.
- The per-spawn scope lookup is accepted; if profiling asks for it, it is cached per scene handle, not replaced by another approach.

### Rejected

- **Approach B — Inject from a scene-loaded hook:** injection can land after `OnSpawned` has already run, and runtime spawns still need a hook per object.
- **Approach C — No container:** scopes, lifetimes and cross-scene wiring are recreated by hand as soon as realm scenes need application services.
- **Approach D — One injector component per networked prefab:** PurrNet gives no ordering between components, so another component's `OnSpawned` can run before the injector has run.

---

## Networking

- Injection is purely local and runs on every peer in `OnEarlySpawn`; nothing about the container is replicated.
- **Late join:** a joining client builds `RootScope` at startup, `SessionScope` when PurrNet loads the workshop and `RealmScope` when it loads a realm for it. The scopes sit on scene objects and run before every other `Awake`, so objects then spawn and inject as usual.
- **Own character:** `NetworkPlayer` opens its `LocalPlayerScope` when this peer becomes its owner and closes it when the character is lost. On teammates' characters the scope exists and stays closed.
- **Disconnect / despawn:** pooled objects are re-injected on their next spawn (`OnEarlySpawn` runs again), so a pooled object reused in another realm gets that realm's services. Unloading a scene disposes its scope; the next session or realm starts with new services.

---

## Unity C# Reference Code

**Status**
- The scopes and installers here are as built. The types of the Inventory module in [Scopes](#scopes) are the design: the build registers `MaterialClock` in `SessionScope` and `PlayerCarrier` in `LocalPlayerScope`, and has no `InventoryTransfer`, `SceneInventory` or `SceneInventoryDirectory`.

```csharp
namespace Armotheca.Core
{
    /// <summary>A container whose content is the list of module installers on its prefab or scene. Knows no module itself.</summary>
    public abstract class AbstractModuleScope : LifetimeScope
    {
        [SerializeField] private AbstractModuleInstaller[] _installers = { };   // ordered by layer, L0 first

        protected override void Configure(IContainerBuilder builder)
        {
            foreach (AbstractModuleInstaller installer in _installers) installer.Install(builder);
        }
    }

    public sealed class RootScope : AbstractModuleScope { }

    /// <summary>The container of a scene. Objects spawned or placed in that scene are injected from it.</summary>
    public abstract class AbstractSceneScope : AbstractModuleScope { }

    /// <summary>On the root of the Workshop scene: the scene's lifetime is the session's lifetime.</summary>
    public sealed class SessionScope : AbstractSceneScope
    {
        private Anchor<SessionScope> _anchor;

        protected override void Awake()
        {
            base.Awake();
            _anchor = Container.Resolve<Anchor<SessionScope>>();
            _anchor.Bind(this);
        }

        protected override void OnDestroy()
        {
            _anchor?.Unbind(this);
            base.OnDestroy();
        }
    }

    /// <summary>Finds the container an object belongs to. Only for what the container cannot build.</summary>
    public static class Scopes
    {
        private static LifetimeScope Root => VContainerSettings.Instance.GetOrCreateRootLifetimeScopeInstance();
        public static SessionScope Session => Root.Container.Resolve<Anchor<SessionScope>>().Current;

        public static LifetimeScope For(GameObject target)
        {
            LifetimeScope scope = LifetimeScope.Find<AbstractSceneScope>(target.scene);
            if (scope && scope.Container != null) return scope;
            SessionScope session = Session;   // PurrNet wakes pooled objects outside of any scene
            return session ? session : Root;
        }
    }

    /// <summary>Base for networked components that need services. Use OnInjected instead of OnEarlySpawn.</summary>
    public abstract class AbstractInjectedNetworkBehaviour : NetworkBehaviour
    {
        protected sealed override void OnEarlySpawn()
        {
            Scopes.For(gameObject).Container.Inject(this);
            OnInjected();
        }

        protected virtual void OnInjected() { }
    }
}
```

`LocalPlayerScope` does not build itself on `Awake`, because whose character it is arrives later:

```csharp
public sealed class LocalPlayerScope : AbstractModuleScope
{
    private Anchor<LocalPlayerScope> _anchor;

    protected override void Awake() { }
    protected override LifetimeScope FindParent() => Scopes.For(gameObject);

    public void Open()    // NetworkPlayer: this peer owns the character
    {
        if (Container != null) return;
        Build();
        _anchor = Container.Resolve<Anchor<LocalPlayerScope>>();
        _anchor.Bind(this);     // GameUiOpener creates GameUiScope
    }

    public void Close()
    {
        if (Container == null) return;
        _anchor.Unbind(this);   // GameUiScope closes first
        DisposeCore();         // LifetimeScope.Dispose would destroy the object as well
    }
}
```

The anchor:

```csharp
namespace Armotheca.Core
{
    /// <summary>Late-bound reference to something that appears and disappears while its holder lives on.</summary>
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

An installer, and consumers that get what they need through private fields:

```csharp
namespace Armotheca.Orders
{
    /// <summary>Session: the letters.</summary>
    public sealed class OrdersSessionInstaller : AbstractModuleInstaller
    {
        [SerializeField] private OrderSettings _settings;
        [SerializeField] private OrderManager _orders;   // placed in the same scene

        public override void Install(IContainerBuilder builder)
        {
            builder.RegisterInstance(_settings);
            builder.RegisterInstance(_orders).AsSelf().As<IRequiredMaterialsSource>();
        }
    }
}
```

```csharp
namespace Armotheca.UI
{
    public sealed class LetterAnnouncer : IStartable, IDisposable   // lives in GameUiScope
    {
        [Inject] private OrderManager _orders;         // SessionScope
        [Inject] private LetterFormatter _formatter;   // GameUiScope
        [Inject] private MessageFeed _messages;        // GameUiScope
    }

    public class LetterDossierPanel : MonoBehaviour   // on the in-game UI prefab, filled by GameUiScope
    {
        [Inject] private OrderManager _orders;         // SessionScope
        [Inject] private PlayerInventory _inventory;   // LocalPlayerScope
        [Inject] private LetterSelection _selection;   // GameUiScope
    }
}
```

---

## Testing Notes

- **EditMode:** plain C# services and domain logic are built with `new` and fake arguments; no container involved.
- **EditMode:** `Anchor<T>` bind, unbind and the double-bind assertion.
- **EditMode:** game code contains no scene searches (`ContentTests`).
- **PlayMode, containers (`ContainerTests`):** every registration of every scope resolves; each scope sees its ancestors and is hidden from them; two open realms share neither state, director nor creatures; leaving closes the session, player and game UI scopes, and the next session gets new services; after leaving the session every anchor is unbound.
- **PlayMode, host + client (`TwoPlayerTests`):** a second process joins, works in the workshop and enters realms, so its objects are injected from the same scopes as the host's.
- **PlayMode, how a test runs (`HostedGame`):** a test is a `Task`, not a coroutine: the test runner abandons a coroutine at the first error in the log and starts the next test beside a session that still runs. `HostedGame.Play` hosts, runs the test, tears the session down and keeps its saves in a folder of their own (`TestSaves`). A test that needs a certain raw asks for it first with a letter (`DriverActions.AskFor`), because a realm guarantees only what letters need.
- **Not tested:** a pooled object that is reused in another realm.

---

## Open Technical Questions

- Cache scope lookups by scene handle if spawn bursts show up in profiling.
- One `OrbSystem` per realm ([_Combat_Module](../Combat/_Combat_Module.md)) instead of one per session: it would move from `SessionScope` to `RealmScope`, and a player's attack would have to reach the system of the place they stand in. It changes replication, not only wiring.

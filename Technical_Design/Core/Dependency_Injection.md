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
    UI -. "creates it, hands over UiNavigator and MessageFeed" .-> GUI
```

| Scope | Module | Where it lives | Lifetime | Holds |
| --- | --- | --- | --- | --- |
| `RootScope` | Core | Prefab set as **Root Lifetime Scope** in `VContainerSettings`; VContainer creates it before the first scene | Application | Network manager, session and lobby services, `AppFlow`, settings, input, camera, playback of sounds and music, `SaveStore` (the save file) |
| `UiScope` | UI | On the UI root prefab, inside the root prefab | Application | `UiNavigator`, `MessageFeed`, `NoticeService`, hosting and joining, the lobby search; injects the menu screens |
| `SessionScope` | Core | Root object of the `Workshop` scene | The session: the scene is loaded on entering the workshop and unloaded on leaving | Host clock, leases, game data, the workshop's managers (orders, progression, pedestal, ritual, orbs), player, door, realm and place lists, realm loading, `SessionSave` |
| `RealmScope` | Exploration | Root object of every realm scene | One realm instance: up to four on the host, one on a client | `RealmLayout`, `MobDirector`, `RealmState` (seed, random streams, challenge, players inside) |
| `LocalPlayerScope` | Core | Child of the character prefab; opened for the local player's own character only | That character | Its `NetworkPlayer`, `PlayerCarrier`, `PlayerInteractor`, `PlayerVitals`; the place they stand in, the music for it, announcement sounds |
| `GameUiScope` | UI | On the in-game UI prefab, created by `GameUiOpener` in `UiScope` when `LocalPlayerScope` opens | Same as its parent | `LetterSelection`, `PlayerSurroundings`, `GameScreens`, the announcers; injects the HUD and the in-game screens |

**Visibility follows the tree.** A container resolves from itself and its ancestors. It never sees its children or siblings. So the interface may ask for anything in the game, and the game cannot ask for the interface. When something below has to reach up:

- **It only notifies:** it raises a C# event and the higher side subscribes.
- **It needs an answer:** it declares a port in Core, and an ancestor holds an [`Anchor<T>`](../Architectures/Module_Architecture.md#binding-a-port-to-its-implementer) that the higher side fills.

**`GameUiScope` is a child of the player, not of `UiScope`,** because a container has one parent and this one needs the game. `UiScope` creates it and passes the two objects both share.

**There is no scope for** the lobby (it decides whether a session exists, so it lives in root), for teammates' characters (a character is one prefab whose parts reference each other), or per module (assemblies already separate modules; scopes separate lifetimes).

A new scope needs the same review as a new module.

### Rules

1. **No spawned objects.** The container holds local services and objects that are **placed in the scene or on the prefab of the scope**: the workshop's managers in `SessionScope`, a realm's director in `RealmScope`, the own character in `LocalPlayerScope`. PurrNet keeps these instances, so a reference to them is valid for the whole life of the scope. They are registered with `RegisterInstance`: the container hands them out but neither creates, injects nor disposes them. Objects spawned at runtime (mobs, nodes, drops, teammates) are never registered; they are found through their director, a directory or PurrNet. `SyncVar<T>` / `SyncList<T>` values are never registered either.
2. **PurrNet's own access stays.** Networking managers and modules are reached through PurrNet (`networkManager.sceneModule`, `tickModule`, `InstanceHandler.GetInstance<T>()`); do not mirror them in the container.
3. **Same registrations on every peer.** Host and clients build identical scopes. Server-only behaviour is guarded inside the service (`isServer`), never by registering different types per peer, or injection fails on clients. State only the host has is an object that stays empty on clients (`RealmState`).
4. **Plain C# first.** Domain logic (order validation, weapon assembly, [DropRoller](_Core_Module.md#shared-types)) takes its inputs as parameters or constructor arguments and never references VContainer.
5. **Private `[Inject]` fields everywhere:** `[Inject] private OrderManager _orders;`, in Unity objects and in plain C# services alike. No constructor and no method injection. A service that has work to do once its fields are set implements `IInitializable` (runs while the container is built) or `IStartable` and is registered with `RegisterEntryPoint`. Constructors with arguments stay for objects the code creates itself with `new` (`Expedition`, `MobStrike`, `GameplayInput`).
6. **Injected fields are not ready in `Awake` / `OnEnable`** of objects in the world. Use them from `OnInjected` / `OnSpawned`, or `OnHostSpawned` for what only the host does (networked) or `OnReady` (`AbstractInjectedView`). An `Update` of a networked component can run before its first spawn, so it checks the field. On UI prefabs they are ready: the container sits on the root (`AbstractUiScope`) and fills everything below it first.
7. **Registration happens in installers only.** One `AbstractModuleInstaller` per module and scope, listed on the scope's prefab or scene: `<Module>Installer` (root), `<Module>SessionInstaller`, `<Module>PlayerInstaller`. Exceptions: `RealmScope` registers its three objects itself, and `GameUiOpener` adds the two objects `UiScope` shares with `GameUiScope`. See [Module_Architecture §6](../Architectures/Module_Architecture.md#6-composition-root).
8. **Async entry points** use VContainer's UniTask integration (`IAsyncStartable`), enabled automatically because UniTask is installed.
9. **Put a registration in the shortest-lived scope that covers all its users.** A service that has to clear itself between sessions is in the wrong scope.
10. **Subscribe in `Start`, unsubscribe in `Dispose`.** Whatever a service of a shorter scope subscribes to may outlive it. The container calls `Dispose` when the scope closes. UI components subscribe in `OnEnable` and unsubscribe in `OnDisable` instead.

---

## Architecture & Implementation Approaches

PurrNet instantiates every networked object itself on clients, and on every peer for scene-placed networked objects. The container never constructs them, so injection has to be hooked into PurrNet's spawn lifecycle.

### Approach A: Inject in `OnEarlySpawn` from the object's scene scope

**Key statements**
- Networked components that need services derive from `AbstractInjectedNetworkBehaviour`.
- Its sealed `OnEarlySpawn()` injects the component from its scene's scope, then calls `OnInjected`.
- PurrNet calls the parameterless `OnEarlySpawn()` once per spawn (also in host mode) and always before that component's `OnSpawned`.
- Scope choice: the `AbstractSceneScope` of the object's scene (`SessionScope` in the workshop, `RealmScope` in a realm); the running session's scope for a pooled object that PurrNet wakes outside of any scene; `RootScope` in the menus.
- PurrNet spawns objects per scene and moves runtime spawns into their scene on clients too, so a mob spawned into a realm is in that realm scene on every peer.
- Ordering limit: PurrNet does not promise that all components of one object finish `OnEarlySpawn` before any of them runs `OnSpawned`.
- A component uses only its **own** injected fields in `OnSpawned`, never another component's.

**Pros**
- One hook covers runtime spawns, scene objects, pooled objects and host mode.
- A component's own `[Inject]` fields are set before its game logic starts.
- Every networked object gets its realm's services.
- No change to PurrNet's pooling.

**Cons**
- Components must derive from `AbstractInjectedNetworkBehaviour` and use `OnInjected` instead of `OnEarlySpawn`.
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
- **Late join:** a joining client builds `RootScope` at startup, `SessionScope` when PurrNet loads the workshop and `RealmScope` when it loads a realm for it. The scopes sit on scene objects and run before every other `Awake`, so objects then spawn and inject as usual.
- **Own character:** `NetworkPlayer` opens its `LocalPlayerScope` when this peer becomes its owner and closes it when the character is lost. On teammates' characters the scope exists and stays closed.
- **Disconnect / despawn:** pooled objects are re-injected on their next spawn (`OnEarlySpawn` runs again), so a pooled object reused in another realm gets that realm's services. Unloading a scene disposes its scope; the next session or realm starts with new services.
- **A leaving player's leases** are freed by `LeaseReleaser` in `SessionScope`, which listens to `ISessionService.OnPlayerLeaving`.

---

## Unity C# Reference Code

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
        [Inject] private MessageFeed _messages;        // handed over by UiScope
    }

    public class LetterDossierPanel : MonoBehaviour   // on the in-game UI prefab, filled by GameUiScope
    {
        [Inject] private OrderManager _orders;         // SessionScope
        [Inject] private PlayerCarrier _carrier;       // LocalPlayerScope
        [Inject] private LetterSelection _selection;   // GameUiScope
    }
}
```

---

## Testing Notes

- **EditMode:** plain C# services and domain logic are built with `new` and fake arguments; no container involved.
- **EditMode:** game code contains no scene searches (`ContentTests`).
- **PlayMode, containers (`ContainerTests`):** every registration of every scope resolves; each scope sees its ancestors and is hidden from them; two open realms share neither state, director nor creatures; leaving closes the session, player and game UI scopes, and the next session gets new services.
- **PlayMode, host + client (`TwoPlayerTests`):** a second process joins, works in the workshop and enters realms, so its objects are injected from the same scopes as the host's.
- **Not tested:** a pooled object that is reused in another realm.

---

## Open Technical Questions

- Cache scope lookups by scene handle if spawn bursts show up in profiling.
- One `OrbSystem` per realm ([_Combat_Module](../Combat/_Combat_Module.md)) instead of one per session: it would move from `SessionScope` to `RealmScope`, and a player's attack would have to reach the system of the place they stand in. It changes replication, not only wiring.
- Pressing Play in a realm scene is refused with an error: a realm needs a session.

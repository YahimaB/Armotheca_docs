---
id: Realm_Loading
type: topic
module: Exploration
status: Draft
---

# Realm Loading

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Realm_Instancing](../../GDD/02_Systems/Exploration/M_Realm_Instancing.md) · [_World_Map](../../GDD/04_Locations/_World_Map.md) · **Related:** [Door_Instances](Door_Instances.md) · [Resource_Nodes](Resource_Nodes.md) · [Mob_AI](Mob_AI.md)

---

## Technical Specifications

- **One scene per realm layout** (`Realm_VerdantCorruption`, ...), authored by hand with tagged anchors: Entry anchor, Exit Portal, Aether Chute, node spawn points, mob spawn zones, Apex Arena gate.
- **Lifetime:** Loaded when its door opens, unloaded when the door ends the expedition (realm empty after the entry window). There is no realm timer. Steps: [Realm Instance Lifetime](#realm-instance-lifetime).
- **Occupancy:** `RealmInstance.SetOccupied` is called by the door whenever the realm goes from empty to occupied and back; Realm Pressure only advances while occupied (see [Mobs](Mob_AI.md)).
- **Bands:** Every spawn point/zone is tagged `Outer`, `Deep` or `Apex`.
- **Population:** On load, the host populates nodes and mobs from the realm's spawn tables with a seed generated per opening (`RealmSeed`), so results are reproducible for debugging and replays.
- **Letter guarantees:** The populator receives the set of materials required by active letters and forces at least one matching node / mob group if this realm can supply it.
- **Isolation:** Realms are positioned far from the workshop origin (or in their own physics scene) so physics queries and audio never leak between spaces.

### Realm Instance Lifetime

```mermaid
stateDiagram-v2
    [*] --> Loading: door opens (host)
    Loading --> Populating: scene loaded, RealmScope built
    Populating --> Active: nodes and mobs spawned from realm seed
    Active --> Active: players enter and leave
    Active --> Unloading: expedition ends
    Unloading --> [*]: objects despawned, RealmScope disposed, scene unloaded
```

- Ownership is hierarchical: the door owns the `RealmInstance`, the instance owns its director and spawned objects, the scope owns its disposables. Unloading walks that tree in reverse; nothing registers itself globally, so nothing is forgotten.
- Anything created for a realm (pools, lookups, subscriptions to root services) is registered with the `RealmScope` as a disposable, or it will outlive the realm.

---

## Architecture & Implementation Approaches

### Approach A: Additive Scene Loading, Root Moved to a Remote Offset at Runtime

**Key statements**
- `SceneManager.LoadSceneAsync(realm, LoadSceneMode.Additive)`.
- After loading, the scene roots are moved to a unique world offset per door slot.

**Pros**
- Simple.
- Matches PurrNet's additive private-scene loading.
- Lighting is baked per scene.
- The same layout can be loaded more than once.

**Cons**
- The load hitch must be hidden by the door-opening animation.
- Precision is fine only within ±10 km, and slot offsets that are never reused grow past that.
- Data baked in world space (static batching, light probes, occlusion culling, NavMesh) does not follow roots that are moved after loading without extra work.
- All realms share one physics scene.

### Approach B: Separate Physics Scenes (`LocalPhysicsMode.Physics3D`)

**Key statements**
- PurrNet loads them directly: `PurrSceneSettings.physicsMode = LocalPhysicsMode.Physics3D`.
- Realms can sit at the same coordinates.

**Pros**
- Total physics isolation, no offsets needed.
- The same layout can be loaded more than once.

**Cons**
- Every physics query must target the right scene.
- More complexity in combat and interaction code.
- Rendering, lighting and audio are not isolated: realms at the same coordinates overlap the workshop and each other unless hidden.

### Approach C: Pre-loaded Realms

**Key statements**
- All realms are kept loaded and toggled.

**Pros**
- No load hitch.

**Cons**
- Memory cost grows with every realm.
- Only viable for the Phase 1 prototype.

### Approach D: Each Realm Authored at Its Own Fixed Offset

**Key statements**
- Every realm scene is built at a reserved position away from the workshop origin, inside the precision limit.
- The scene is never moved at runtime.
- Offsets are reserved per realm and checked by a data test: unique, separated, within the limit.
- The host loads the scene additively as a private PurrNet scene, as in Approach A.
- One instance per realm at a time, matching one door per realm ([Door Assets](../Progression/_Progression_Module.md#door-assets)).
- All realms share the default physics scene; separation is by distance.

**Pros**
- Baked lighting, light probes, occlusion data, NavMesh and static batching work as authored.
- No runtime offset bookkeeping and no drift over a long session.
- Coordinates are identical on every peer by construction.
- Physics queries need no scene argument.

**Cons**
- The same layout cannot be loaded twice at once.
- Offsets must be planned and validated.
- Level art is built away from the scene origin.
- If the design later needs two instances of one layout, Approach B is required for the second.

### Selected: Approach D

**Key decisions**
- The design has one door per realm, so one instance per layout is enough.
- Baked lighting and occlusion are needed to meet the scene budgets ([Technical Overview §2](../Technical_Overview.md#2-target-specifications)), so scenes must not move after baking.
- The runtime slot offsets of Approach A are never reused and leave the stated precision limit after a few expeditions.
- Approach B isolates physics only and adds a scene argument to every query in Combat and Interaction.
- Approach C remains acceptable for the Phase 1 single-realm prototype.
- The choice stays listed in [Technical Overview §5](../Technical_Overview.md#5-open-technical-decisions) until the Phase 1 spike confirms it.

---

## Networking

- Each realm instance is loaded additively by the host as a **private** PurrNet scene (`networkManager.sceneModule.LoadSceneAsync(name, new PurrSceneSettings { mode = LoadSceneMode.Additive, isPublic = false })`). The host adds entering players with `AddPlayerToScene` and removes them with `RemovePlayerFromScene`; only added players load the scene. Clients that never enter a realm do not load it, saving memory on non-hosts; a client that leaves unloads it when the host removes it from the scene.
- Realm objects (nodes, mobs, drops) are spawned in the realm scene and replicate only to players in that scene, so players in the workshop do not receive realm traffic. Runtime spawns land in the realm scene on every client too.
- The realm scene is authored at its offset (Approach D), so its coordinates are identical on every machine that loads it without any runtime move.
- Populated nodes and mobs are host-spawned network objects; only the seed and the guarantee list need to be logged for debugging.

---

## Unity C# Reference Code

> The sample uses Unity's `SceneManager` for brevity. In production, the host loads realms through PurrNet's `ScenesModule` as private scenes (`AddPlayerToScene` for players entering the realm, `UnloadSceneAsync(sceneId)` when the expedition ends), and population runs only on the host.

```csharp
using System;
using System.Collections.Generic;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;
using UnityEngine.SceneManagement;
using VContainer;
using Armotheca.Core;

namespace Armotheca.Exploration
{
    public enum RealmBand { Outer, Deep, Apex }

    [CreateAssetMenu(menuName = "Armotheca/Exploration/Realm Definition")]
    public class RealmDefinition : ScriptableObject
    {
        [SerializeField] private ElementType[] _mainElements;

        [field: SerializeField] public string RealmId { get; private set; }            // "VerdantCorruption"
        [field: SerializeField] public string DisplayNameKey { get; private set; }
        [field: SerializeField] public string SceneName { get; private set; }
        [field: SerializeField] public Vector3 AuthoredOrigin { get; private set; }    // where the scene is built; checked by a data test
        [field: SerializeField] public NodeSpawnTable NodeTable { get; private set; }  // see Resource Gathering
        [field: SerializeField] public MobSpawnTable MobTable { get; private set; }    // see Mobs
        [field: SerializeField] public string ApexGuardianId { get; private set; }
        [field: SerializeField] public string CatalystId { get; private set; }

        public IReadOnlyList<ElementType> MainElements => _mainElements;
    }

    /// <summary>Placed in each realm scene, which is built at its AuthoredOrigin and never moved. Collects the scene's anchors.</summary>
    public class RealmLayout : MonoBehaviour
    {
        public Transform EntryAnchor;
        public ExitPortal ExitPortal;
        public AetherDropChute DropChute;
        public MobDirector MobDirector;                       // part of the realm scene, so it unloads with it
        public List<NodeSpawnPoint> NodeSpawnPoints = new();
        public List<MobSpawnZone> MobSpawnZones = new();
    }

    /// <summary>One random stream per concern, all derived from the realm seed, so they do not disturb each other.</summary>
    public enum RealmStream { Nodes = 1, Mobs = 2, Drops = 3 }

    public class RealmInstance
    {
        public RealmDefinition Definition { get; }
        public RealmLayout Layout { get; }
        public Scene Scene { get; }
        public int Seed { get; }
        public System.Random NodeRng { get; }
        public System.Random MobRng { get; }
        public System.Random DropRng { get; }

        public Transform EntryAnchor => Layout.EntryAnchor;
        public ExitPortal ExitPortal => Layout.ExitPortal;
        public MobDirector Mobs => Layout.MobDirector;
        public bool IsOccupied { get; private set; }

        public RealmInstance(RealmDefinition definition, RealmLayout layout, Scene scene, int seed)
        {
            Definition = definition;
            Layout = layout;
            Scene = scene;
            Seed = seed;
            NodeRng = new System.Random(StreamSeed(seed, RealmStream.Nodes));
            MobRng = new System.Random(StreamSeed(seed, RealmStream.Mobs));
            DropRng = new System.Random(StreamSeed(seed, RealmStream.Drops));
        }

        public void SetOccupied(bool occupied)
        {
            IsOccupied = occupied;
            Mobs.SetOccupied(occupied); // Realm Pressure pauses while nobody is inside
        }

        private static int StreamSeed(int seed, RealmStream stream) => unchecked(seed * 486187739 + (int)stream);
    }

    /// <summary>Fills a loaded realm on the host: nodes from a pure plan, then the mob director.</summary>
    public sealed class RealmPopulator
    {
        private readonly List<NodePlacement> _plan = new();

        public async UniTask PopulateAsync(RealmInstance realm, ISet<string> requiredMaterialIds, CancellationToken cancellation)
        {
            RealmDefinition definition = realm.Definition;
            RealmLayout layout = realm.Layout;

            _plan.Clear();
            NodePlacementPlanner.Plan(definition.NodeTable, layout.NodeSpawnPoints, requiredMaterialIds, realm.NodeRng, _plan);
            await NodeSpawner.SpawnAsync(_plan, layout.NodeSpawnPoints, realm.DropRng, cancellation);

            layout.MobDirector.Begin(definition.MobTable, layout.MobSpawnZones, realm.MobRng, realm.DropRng, requiredMaterialIds);
        }
    }

    /// <summary>Loads and unloads realm scenes on the host. Registered in SessionScope.</summary>
    public class RealmInstanceService : MonoBehaviour
    {
        [Inject] private IRequiredMaterialsSource _requiredMaterials;   // the workshop's OrderManager

        private readonly RealmPopulator _populator = new();
        private readonly HashSet<string> _required = new();
        private readonly System.Random _seedSource = new();    // host only; every seed is logged with the build version

        public async UniTask<RealmInstance> LoadAsync(RealmDefinition realm, CancellationToken cancellation)
        {
            await SceneManager.LoadSceneAsync(realm.SceneName, LoadSceneMode.Additive).ToUniTask(cancellationToken: cancellation);

            // One instance per realm at a time, so the scene can be found by name. It stays where it was authored.
            Scene scene = SceneManager.GetSceneByName(realm.SceneName);
            RealmLayout layout = FindLayout(scene);

            var instance = new RealmInstance(realm, layout, scene, _seedSource.Next());

            _required.Clear();
            _requiredMaterials.CollectRequiredMaterialIds(_required);   // letter guarantees
            await _populator.PopulateAsync(instance, _required, cancellation);

            return instance;
        }

        public void Unload(RealmInstance instance)
        {
            if (instance == null) return;
            SceneManager.UnloadSceneAsync(instance.Scene).ToUniTask().Forget();   // spawned nodes and mobs live in the scene
        }

        private static RealmLayout FindLayout(Scene scene)
        {
            foreach (GameObject root in scene.GetRootGameObjects())
            {
                RealmLayout layout = root.GetComponentInChildren<RealmLayout>();
                if (layout != null) return layout;
            }
            throw new InvalidOperationException($"Realm scene '{scene.name}' has no RealmLayout.");
        }
    }
}
```

- **In the build,** what is rolled for one opening (definition, seed, streams, challenge, players inside) is a `RealmState` registered in the scene's `RealmScope`, so the director, nodes and creatures inject it instead of receiving it as arguments. The host fills it after loading; on clients it stays empty. `RealmInstance` is the door's handle: scene, layout and that state ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).
- `IRequiredMaterialsSource` is a port in [Core](../Core/_Core_Module.md#shared-types) implemented by `OrderManager`.
- A data test checks every `RealmDefinition.AuthoredOrigin`: unique, separated from the workshop and from each other, inside the precision limit.

---

## Open Technical Questions

- Does any design need two instances of one realm layout at the same time? Step 2 of the [Phase 1 spike](../Networking/_Networking_Module.md#phase-1-spike-must-pass-before-committing-further) tests that case; with Approach D it only has to prove that two different realms stay separate.
- Reserved offset per realm and the minimum separation between realms.

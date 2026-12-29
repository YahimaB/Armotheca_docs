---
id: Realm_Loading
type: topic
module: Exploration
status: Draft
---

# Realm Loading

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Realm_Instancing](../../GDD/02_Systems/Exploration/M_Realm_Instancing.md) · [_World_Map](../../GDD/04_Locations/_World_Map.md)

**Contents:** [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Unity C# Reference Code](#unity-c-reference-code) · [Open Technical Questions](#open-technical-questions)

---

## Technical Specifications

- **One scene per realm layout** (`Realm_VerdantCorruption`, ...), authored by hand with tagged anchors: Entry anchor, Exit Portal, Aether Chute, node spawn points, mob spawn zones, Apex Arena gate.
- **Population:** The host fills the realm after loading, from its spawn tables and the seed of this opening ([Data_Architecture §7](../Architectures/Data_Architecture.md#7-randomness)). The materials of active letters are passed in for the guarantees of [M_Node_Spawning](../../GDD/02_Systems/Exploration/M_Node_Spawning.md#rules) and [M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md#rules).
- **Scene inventory:** Each realm has a `SceneInventory` of its own, which holds every unit that lies loose in it as a `WorldItem` ([_Inventory_Module › The Scene Inventory](../Inventory/_Inventory_Module.md#the-scene-inventory)). A discarded realm takes them with it.
- **Isolation:** Realms are placed far from the workshop origin, so physics queries and audio never leak between spaces.
- **Performance:** ≤ 150 MB per loaded realm, up to 4 at once (one per owned door).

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

- Ownership is hierarchical: the door owns the `RealmInstance`, the instance owns its director, its `SceneInventory` and spawned objects, the scope owns its disposables. Unloading walks that tree in reverse; nothing registers itself globally, so nothing is forgotten.
- Anything created for a realm (pools, lookups, subscriptions to root services) is registered with the `RealmScope` as a disposable, or it will outlive the realm.

---

## Architecture & Implementation Approaches

### Selected: Approach D — Each realm authored at its own fixed offset

**Key statements**
- Every realm scene is built at a reserved position away from the workshop origin, within ±10 km so precision stays fine, and is never moved at runtime.
- A data test checks every `RealmDefinition.AuthoredOrigin`: unique, separated from the workshop and from each other, inside the limit. Void rooms follow the same rule: at least 500 m from any other place; the generator sets them 600 m apart.
- The host loads the scene additively as a private PurrNet scene. The door-opening animation hides the load hitch.
- One instance per realm at a time, matching one door per realm.
- All realms share the default physics scene; separation is by distance.

**Key decisions**
- The design has one door per realm, so one instance per layout is enough.
- Baked lighting, light probes, occlusion data, NavMesh and static batching are needed to meet the scene budgets ([Technical Overview §2](../Technical_Overview.md#2-target-specifications)), so scenes must not move after baking.
- Coordinates must be identical on every peer, and physics queries must not need a scene argument.
- The choice stays listed in [Technical Overview §5](../Technical_Overview.md#5-open-technical-decisions) until the Phase 1 spike confirms it.

### Rejected

- **Approach A — Root moved to a remote offset at runtime:** data baked in world space does not follow moved roots, and offsets that are never reused leave the precision limit after a few expeditions.
- **Approach B — Separate physics scenes (`LocalPhysicsMode.Physics3D`):** every query in Combat and Interaction needs a scene argument, and rendering, lighting and audio stay shared. It is the fallback if the design ever needs two instances of one layout.
- **Approach C — Pre-loaded realms:** memory grows with every realm; acceptable only for the Phase 1 single-realm prototype.

---

## Networking

- Each realm instance is loaded additively by the host as a **private** PurrNet scene (`networkManager.sceneModule.LoadSceneAsync(name, new PurrSceneSettings { mode = LoadSceneMode.Additive, isPublic = false })`). The host adds entering players with `AddPlayerToScene` and removes them with `RemovePlayerFromScene`; only added players load the scene. Clients that never enter a realm do not load it, saving memory on non-hosts; a client that leaves unloads it when the host removes it from the scene.
- Realm objects (nodes, mobs, the `WorldItem`s of its scene inventory) are spawned in the realm scene; runtime spawns land in it on every client too. Who receives them: [Network_Architecture §5](../Architectures/Network_Architecture.md#5-interest-management).
- Populated nodes and mobs are host-spawned network objects; only the seed and the guarantee list need to be logged for debugging.

---

## Unity C# Reference Code

> The sample uses Unity's `SceneManager` for brevity. In production, the host loads realms through PurrNet's `ScenesModule` as private scenes (`AddPlayerToScene` for players entering the realm, `UnloadSceneAsync(sceneId)` when the expedition ends), and population runs only on the host.

**Status**
- `RealmLayout` does not show a `SceneInventory`. In the design it is part of the realm scene, as the `MobDirector` is.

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
            SceneManager.UnloadSceneAsync(instance.Scene).ToUniTask().Forget();   // spawned nodes, mobs and WorldItems live in the scene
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

---

## Open Technical Questions

- Does any design need two instances of one realm layout at the same time?
- Reserved offset per realm and the minimum separation between realms.

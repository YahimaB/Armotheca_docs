---
id: Resource_Nodes
type: topic
module: Exploration
status: Draft
---

# Resource Nodes

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Harvesting](../../GDD/02_Systems/Exploration/M_Harvesting.md) · [M_Node_Spawning](../../GDD/02_Systems/Exploration/M_Node_Spawning.md) · [M_Harvest_Rigs](../../GDD/02_Systems/Exploration/M_Harvest_Rigs.md)

**Contents:** [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Harvest Rigs](#harvest-rigs) · [Unity C# Reference Code](#unity-c-reference-code)

---

## Technical Specifications

- **What a node holds:** each node has a `NodeInventory` ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). Its `YieldSlots` are filled once, when the realm opens: `DropRoller` ([_Core_Module](../Core/_Core_Module.md#shared-types)) rolls the drop table from the realm's drop stream, and `Fill` puts the units in. The design: [M_Harvesting › The Node Inventory](../../GDD/02_Systems/Exploration/M_Harvesting.md#the-node-inventory).
- **Drops:** a strike that yields calls `NodeInventory.DropYield(count)`. The units go into the realm's `SceneInventory` with a small scatter, each a `WorldItem` marked `AutoCollect` ([_Inventory_Module › The Scene Inventory](../Inventory/_Inventory_Module.md#the-scene-inventory)).
- **Used up:** a node whose inventory is empty is used up and despawns. One that is left half harvested keeps the rest, and what is still in a node that goes with an overrun rig or with the realm is gone.
- **Picking up:** a drop goes into the backpack of a player who walks over it: `LootCollector` in Interaction calls `PlayerInventory.Take`. With a full backpack it stays where it lies.
- **Performance:** ≤ 40 nodes per realm; nodes are static colliders, no per-frame update unless being harvested.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Hit-count nodes, a pure placement plan and realm-scoped services

**Key statements**
- Harvesting is a hold interaction that lands discrete strikes; it reuses prompts, interruption and helper limits of [_Interaction_Module](../Interaction/_Interaction_Module.md).
- The node uses `HoldProgress` for its helpers: one completed cycle is one strike.
- `ResourceNode` spreads the units of its inventory over its hits, so the last hit brings out the last unit.
- `NodePlacementPlanner` is a pure function: spawn table, spawn points by band, required materials and the node RNG stream in; a list of (point, node definition, rare flag) out.
- A host-side spawner turns the plan into network spawns, a bounded number per frame.
- What each node will give is rolled when the realm opens, from the realm's drop stream; there is no static state, so two realms never share or disturb each other's randomness.

**Key decisions**
- Harvest input must match every other world object.
- Placement and letter guarantees are rules and must be testable without a scene.
- Randomness must be host-seeded per realm.

### Rejected

- **Approach A — Hit-count nodes placed by one static method:** placement cannot be tested without a scene, and all realms share one static drop RNG.
- **Approach B — Nodes damaged by weapon hits:** gathering depends on the equipped weapon and combat hit detection. Still an open question in [M_Harvesting](../../GDD/02_Systems/Exploration/M_Harvesting.md#open-questions).
- **Approach D — One networked component for all nodes of a realm:** it saves little at the node cap, and targeting and intents need an index path. It is the fallback if profiling shows node spawning or replication to be a cost.

---

## Networking

- Host owns node hit counts and spawning; clients receive `OnStruck(hitIndex)` events for VFX/SFX and a `Harvested` event.
- The host alone fills a `NodeInventory` and drops from it. Its slots replicate as those of every inventory ([_Inventory_Module › Networking](../Inventory/_Inventory_Module.md#networking)).
- Drops are host-spawned `WorldItem`s; the host checks each `PlayerInventory.Take` and moves the unit.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ResourceNodeDefinition` | hits required, strike interval, `MaxHelpers` | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |
| `ResourceNodeDefinition` | drop tables: the main material first, then chance extras (Bark and Sap at the two trees of L01) | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |
| `RigSettings` | set-up time, seconds per unit, health, most per realm | [Exploration › Harvest Rigs](../../GDD/06_Balancing/Exploration.md#harvest-rigs) |
| `NodeSpawnTable` | active fraction per band, rare chance | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |

---

## Harvest Rigs

- **The rig is a unit in the backpack** until it is planted.
- **Planting** is an option of `ResourceNode`, held on the options button and offered to a player with a `HarvestRig` in the backpack ([M_Targeting › Options](../../GDD/02_Systems/Interaction/M_Targeting.md#options)). Holding interact still harvests the node. `RigPlanting`, an `AbstractConfirmHold` beside the node, runs it. Blocked with `Occupied` while a rig stands there, with `Busy` while somebody harvests, with `NoRoom` when the realm has its most. On completion the host takes the first rig out of the backpack, spawns `PF_Realm_HarvestRig` at the node and marks the node as taken; a taken node offers nothing. Ambushers beside the node wake up as from a strike.
- **`HarvestRig`** (networked, spawned into the realm scene) has a `Health` on the players' team and is an `IPrey` ([_Combat_Module › Targets](../Combat/_Combat_Module.md#targets)) that adds itself to the realm's `TargetField`: the flow field leads to it, touches and the shots of spitters hurt it. After a hit it cannot be hurt for as long as a player cannot: without that, a crowd would break it within a second.
- **Work:** a deadline tick; when it comes, one unit of the node's main material goes to the basket of the realm's door through `Expedition` ([Door_Instances › Baskets and Hatches](Door_Instances.md#baskets-and-hatches)) after the chute's delay, and a counter goes up. The unit is a number in the basket's storage, never an object, so a rig costs no traffic but its counter. It is not taken from the `NodeInventory`: a rig does not use its node up.
- **Overrun:** at zero health the rig leaves the `TargetField` at once, and a second later the host despawns rig and node. Every peer in the realm hears of it from the replicated health.
- **`RigRegister`**, plain, in `RealmScope` on every peer: the rigs that stand, for the limit and the HUD arrow; the units they send, for `Expedition`; and the news of an overrun one, for the messages. `MobDirector.Rigs` leads to it from outside the realm's container. The door counts the rigs on its basket, because a player at home has not loaded the realm.
- **Replicated:** health, material, rare or not, units sent, tick of the next unit; `UI_Rig_State` reads them.
- **Making one** is an ordinary recipe of the Rivet Stamp ([Tech_Tree_Data](../Processing/Tech_Tree_Data.md#the-table)); on the item side it is a solid without conditions.

---

## Unity C# Reference Code

**Status**
- `ResourceNode` still blocks harvesting with `HandsFull` unless `HandsFree` is true. In the design nothing in the backpack blocks harvesting, and both checks go.
- `ResourceNode` still offers harvesting alone. In the design it also offers planting, on the options button.
- `ResourceNode` still rolls its drops at the last strike and hands item IDs to a spawner with `OnHarvested`. In the design they are rolled when the realm opens, lie in the `NodeInventory`, and come out strike by strike with `DropYield`.

### Data and Placement Plan

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Exploration
{
    public enum HarvestTool { Pickaxe, Axe }

    [CreateAssetMenu(menuName = "Armotheca/Exploration/Resource Node")]
    public class ResourceNodeDefinition : ScriptableObject
    {
        [SerializeField] private List<DropEntry> _drops = new();
        [SerializeField] private List<DropEntry> _rareVariantDrops = new();
        [SerializeField] private List<string> _providesMaterialIds = new();   // for letter guarantees

        [field: SerializeField] public string NodeId { get; private set; }             // "IronVein"
        [field: SerializeField] public string DisplayNameKey { get; private set; }
        [field: SerializeField] public ResourceNode Prefab { get; private set; }
        [field: SerializeField] public HarvestTool Tool { get; private set; }

        // Exploration › Nodes
        [field: SerializeField, Min(1)] public int HitsRequired { get; private set; }
        [field: SerializeField] public float StrikeInterval { get; private set; }
        [field: SerializeField, Min(1)] public int MaxHelpers { get; private set; }

        public IReadOnlyList<DropEntry> Drops => _drops;
        public IReadOnlyList<DropEntry> RareVariantDrops => _rareVariantDrops;
        public IReadOnlyList<string> ProvidesMaterialIds => _providesMaterialIds;
    }

    [Serializable]
    public struct WeightedNode
    {
        public ResourceNodeDefinition Node;
        [Min(0f)] public float Weight;
    }

    [Serializable]
    public class BandNodeTable
    {
        public RealmBand Band;
        [Range(0f, 1f)] public float MinActiveFraction;
        [Range(0f, 1f)] public float MaxActiveFraction;
        public List<WeightedNode> Entries = new();
    }

    [CreateAssetMenu(menuName = "Armotheca/Exploration/Node Spawn Table")]
    public class NodeSpawnTable : ScriptableObject
    {
        [SerializeField] private List<BandNodeTable> _bands = new();

        [field: SerializeField, Range(0f, 1f)] public float RareVariantChance { get; private set; }

        public IReadOnlyList<BandNodeTable> Bands => _bands;
    }

    public class NodeSpawnPoint : MonoBehaviour
    {
        public RealmBand Band;
    }

    /// <summary>One decision of the plan: which node goes on which spawn point.</summary>
    public readonly struct NodePlacement
    {
        public readonly int PointIndex;
        public readonly ResourceNodeDefinition Node;
        public readonly bool Rare;

        public NodePlacement(int pointIndex, ResourceNodeDefinition node, bool rare)
        {
            PointIndex = pointIndex;
            Node = node;
            Rare = rare;
        }
    }

    /// <summary>
    /// Decides what a realm contains. Pure: it reads the table, the bands of the spawn points and a seeded stream,
    /// and writes a plan. It creates nothing, so placement and letter guarantees are tested without a scene.
    /// </summary>
    public static class NodePlacementPlanner
    {
        public static void Plan(NodeSpawnTable table, IReadOnlyList<NodeSpawnPoint> points, ISet<string> requiredMaterialIds,
                                System.Random rng, List<NodePlacement> results)
        {
            var missing = new HashSet<string>(requiredMaterialIds);
            var bandPoints = new List<int>();

            foreach (BandNodeTable band in table.Bands)
            {
                bandPoints.Clear();
                for (int i = 0; i < points.Count; i++)
                    if (points[i].Band == band.Band) bandPoints.Add(i);
                Shuffle(bandPoints, rng);

                float fraction = Mathf.Lerp(band.MinActiveFraction, band.MaxActiveFraction, (float)rng.NextDouble());
                int activeCount = Mathf.RoundToInt(bandPoints.Count * fraction);

                for (int i = 0; i < activeCount; i++)
                {
                    // Letter guarantee first: a node that supplies a still-missing material, if this band has one.
                    ResourceNodeDefinition node = FindProvider(band, missing) ?? PickWeighted(band, rng);
                    foreach (string id in node.ProvidesMaterialIds) missing.Remove(id);

                    results.Add(new NodePlacement(bandPoints[i], node, rng.NextDouble() < table.RareVariantChance));
                }
            }
        }

        private static ResourceNodeDefinition FindProvider(BandNodeTable band, ISet<string> missing)
        {
            if (missing.Count == 0) return null;
            foreach (WeightedNode entry in band.Entries)
                foreach (string id in entry.Node.ProvidesMaterialIds)
                    if (missing.Contains(id)) return entry.Node;
            return null;
        }

        private static ResourceNodeDefinition PickWeighted(BandNodeTable band, System.Random rng)
        {
            float total = 0f;
            foreach (WeightedNode e in band.Entries) total += e.Weight;
            double roll = rng.NextDouble() * total;
            foreach (WeightedNode e in band.Entries)
            {
                roll -= e.Weight;
                if (roll <= 0d) return e.Node;
            }
            return band.Entries[^1].Node;
        }

        private static void Shuffle(List<int> list, System.Random rng)
        {
            for (int i = list.Count - 1; i > 0; i--)
            {
                int j = rng.Next(i + 1);
                (list[i], list[j]) = (list[j], list[i]);
            }
        }
    }
}
```

### Spawner and Node

```csharp
using System;
using System.Collections.Generic;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Interaction;

namespace Armotheca.Exploration
{
    /// <summary>Turns a plan into spawned nodes on the host, a bounded number per frame.</summary>
    public static class NodeSpawner
    {
        private const int SpawnsPerFrame = 8;

        public static async UniTask SpawnAsync(IReadOnlyList<NodePlacement> plan, IReadOnlyList<NodeSpawnPoint> points,
                                               System.Random dropRng, CancellationToken cancellation)
        {
            for (int i = 0; i < plan.Count; i++)
            {
                NodePlacement placement = plan[i];
                Transform point = points[placement.PointIndex].transform;

                // A host-side Instantiate of a networked prefab is a network spawn (ServerStrict).
                ResourceNode node = UnityEngine.Object.Instantiate(placement.Node.Prefab, point.position, point.rotation, point);
                node.Initialize(placement.Node, placement.Rare, dropRng);

                if ((i + 1) % SpawnsPerFrame == 0) await UniTask.Yield(PlayerLoopTiming.Update, cancellation);
            }
        }
    }

    /// <summary>Harvestable node: a hold interaction that lands discrete strikes. Host-authoritative.</summary>
    public class ResourceNode : MonoBehaviour, IContinuousInteractable, IPlayerBound
    {
        private const byte OptionHarvest = 0;

        [Inject] private IHostClock _clock;
        [Inject] private PlayerBindings _playerBindings;

        private readonly List<string> _dropBuffer = new();
        private ResourceNodeDefinition _definition;
        private System.Random _dropRng;       // the realm's drop stream; never static, never shared between realms
        private HoldProgress _strikeProgress; // one cycle = one strike; N helpers strike N times as often
        private bool _isRare;
        private bool _isHarvested;
        private int _hitsTaken;

        public Transform Transform => transform;
        public string NameKey => _definition.DisplayNameKey;
        public float Progress01 => _definition == null ? 0f : (float)_hitsTaken / _definition.HitsRequired;

        public event Action<int> OnStruck;                 // hit index, for VFX/SFX and ambusher wake-up
        public event Action<Vector3, List<string>> OnHarvested;

        public void Initialize(ResourceNodeDefinition nodeDefinition, bool rare, System.Random realmDropRng)
        {
            _definition = nodeDefinition;
            _isRare = rare;
            _dropRng = realmDropRng;
            _hitsTaken = 0;
            // Every helper lands a strike per StrikeInterval, so each extra helper adds a full share of speed.
            _strikeProgress = new HoldProgress(_definition.StrikeInterval, _definition.MaxHelpers, extraHelperSpeedBonus: 1f,
                                              retentionTicks: uint.MaxValue);
        }

        public int GetOptions(IInteractor interactor, InteractionOption[] buffer)
        {
            if (_isHarvested) return 0;

            BlockedReason blocked =
                !interactor.HandsFree ? BlockedReason.HandsFull
                : _strikeProgress.CanJoin(interactor.PlayerId) ? BlockedReason.None
                : BlockedReason.Busy;
            string verb = _definition.Tool == HarvestTool.Pickaxe ? "verb.mine" : "verb.chop";
            buffer[0] = new InteractionOption(OptionHarvest, InteractionTrigger.Hold, verb, blocked);
            return 1;
        }

        public bool Begin(byte optionId, IInteractor interactor) =>
            optionId == OptionHarvest && !_isHarvested && interactor.HandsFree &&
            _strikeProgress.Join(interactor.PlayerId, _clock.Tick);

        public void End(IInteractor interactor) => ReleasePlayer(interactor.PlayerId);

        /// <summary>Called by End, and through PlayerBindings when the player leaves the session.</summary>
        public void ReleasePlayer(ulong playerId) => _strikeProgress?.Leave(playerId);

        private void Start() => _playerBindings.Register(this);   // injected fields are not ready in Awake
        private void OnDestroy() => _playerBindings.Unregister(this);

        public bool IsHeldBy(ulong playerId) => !_isHarvested && _strikeProgress.Has(playerId);

        /// <summary>Host tick, only while someone is harvesting: the node costs nothing when idle.</summary>
        public void HostTick(uint tick)
        {
            if (_isHarvested || _strikeProgress.HelperCount == 0) return;
            if (_strikeProgress.Advance(_clock.TickSeconds, tick)) Strike();
        }

        private void Strike()
        {
            _hitsTaken++;
            OnStruck?.Invoke(_hitsTaken);
            if (_hitsTaken >= _definition.HitsRequired) Harvest();
        }

        private void Harvest()
        {
            _isHarvested = true;
            _strikeProgress.ClearHelpers();   // ends the hold for every helper

            _dropBuffer.Clear();
            DropRoller.Roll(_definition.Drops, _dropRng, _dropBuffer);
            if (_isRare) DropRoller.Roll(_definition.RareVariantDrops, _dropRng, _dropBuffer);
            OnHarvested?.Invoke(transform.position, _dropBuffer); // they are dropped into the realm's SceneInventory

            Destroy(gameObject);             // a host-side Destroy of a networked object is a despawn
        }
    }
}
```

- Progress on a node is its hit count, which is kept for the lifetime of the realm, so the hold itself needs no retention.

## Testing Notes

- EditMode: a node gives exactly the units its inventory was filled with, the last one with the last hit; a node left half harvested keeps the rest; a rig takes nothing from it.
- **Seen in Play on 2026-12-28:** a rig on an Iron Vein stood after a hold of 2 s, sent its first ore after 8 s, which lay in the basket 1.5 s later, and was overrun by twelve mites after 25 to 50 s while its player stood far away; the node was gone with it, and the ore stayed.
- EditMode: every raw of [_Item_List](../../GDD/03_Entities/Items/_Item_List.md#raw-materials) that names a node is in the drops of one; each realm has its timber.
- PlayMode, two peers: a rig sends the same number both see; the node cannot be harvested beside it; it breaks under a horde, and what it sent is still in the basket after the realm has closed.

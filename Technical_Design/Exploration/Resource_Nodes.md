---
id: Resource_Nodes
type: topic
module: Exploration
status: Draft
---

# Resource Nodes

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Harvesting](../../GDD/02_Systems/Exploration/M_Harvesting.md) · [M_Node_Spawning](../../GDD/02_Systems/Exploration/M_Node_Spawning.md) · **Related:** [Realm_Loading](Realm_Loading.md) · [_Interaction_Module](../Interaction/_Interaction_Module.md)

---

## Technical Specifications

- **Node definition:** `ResourceNodeDefinition` (SO): node ID, prefab, hits required, strike interval, drop table, rare variant drop table, tool animation type (Pickaxe / Axe).
- **Spawn tables:** `NodeSpawnTable` per realm with per-band active fraction and weighted node entries.
- **Harvesting:** `ResourceNode` implements `IContinuousInteractable` with `MaxHelpers` ([Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes)). While held, each helper lands a strike every `strikeInterval` seconds ([Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes)); each strike = 1 hit.
- **Drops:** Rolled with `DropRoller` (see [Technical Overview](../Technical_Overview.md)) using the realm seed's RNG; spawned as `WorldItem` pickups with a small scatter. Walking over a pickup auto-adds it to the harvester's backpack if there is room.
- **No respawn** within a realm instance.
- **Performance:** ≤ 40 nodes per realm; nodes are static colliders, no per-frame update unless being harvested.

---

## Architecture & Implementation Approaches

### Approach A: Hit-Count Nodes on Continuous Interaction

**Key statements**
- Harvest is a hold interaction that emits discrete strikes.
- It reuses interaction prompts, interruption and helper limits.
- `NodePopulator` picks and spawns the nodes of a realm from its spawn table and seed.

**Pros**
- One input model for all world objects.
- Strikes give crunchy per-hit feedback.

**Cons**
- Population picks and instantiates in one static method, so placement cannot be tested without a scene.
- The node tracks helpers itself instead of sharing the interaction module's helper logic.
- The drop RNG is a static field shared by all realms.
- The helper limit is a constant in code although the Data table assigns it to balancing.

### Approach B: Nodes Damaged by Weapon Hits (combat system)

**Key statements**
- Nodes implement `IDamageable` and are harvested by attacking them.

**Pros**
- No separate harvest input.

**Cons**
- Couples gathering to the equipped weapon and combat hit detection.
- Mixes two concerns.
- Kept as an open design question.

### Approach C: Approach A with a Pure Placement Plan and Realm-Scoped Services

**Key statements**
- Harvesting stays a hold interaction with discrete strikes.
- `NodePlacementPlanner` is a pure function: spawn table, spawn points by band, required materials and the node RNG stream in; a list of (point, node definition, rare flag) out.
- A host-side spawner turns the plan into network spawns, a bounded number per tick.
- The node uses the interaction module's `HoldProgress` for helpers and takes its helper limit from data.
- Drops are rolled with the realm's drop stream, obtained from the realm scope; there is no static state.

**Pros**
- Placement and letter guarantees are testable in EditMode from a seed.
- Two realms never share or disturb each other's randomness.
- Helper rules exist once.
- The cost of populating a realm is spread over several ticks.

**Cons**
- Planning and spawning are two steps that must be kept consistent.
- The node depends on a realm-scoped service and therefore on injection.

### Approach D: Node Field — One Networked Component per Realm

**Key statements**
- A single `NodeField` component replicates the state of every node (definition, hits taken, harvested) as one list.
- Node objects are local visuals with colliders, created on each peer from that list.
- A strike is an intent addressed to the field with a node index.

**Pros**
- One networked object instead of up to 40.
- Late join and realm entry receive all nodes in one list.
- Less spawn traffic when a realm opens.

**Cons**
- Nodes are no longer ordinary networked interactables, so targeting and intents need an index path.
- Per-node presentation must be driven from list changes.
- Saves little at the current node cap.

### Selected: Approach C

**Key decisions**
- Harvest input must match every other world object, which rules out Approach B.
- Placement and letter guarantees are rules and must be testable without a scene.
- A static RNG contradicts host-seeded randomness per realm.
- Approach D is the fallback if profiling shows node spawning or replication to be a cost at the node cap; it is not justified before that measurement.

---

## Networking

- Host owns node hit counts and spawning; clients receive `OnStruck(hitIndex)` events for VFX/SFX and a `Harvested` event.
- Drops are host-spawned network objects; backpack additions are host-validated.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ResourceNodeDefinition` | hits required, strike interval | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |
| `ResourceNodeDefinition` | drop tables | Not yet defined |
| `NodeSpawnTable` | active fraction per band, rare chance | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |
| `ResourceNodeDefinition` | `MaxHelpers` | [Exploration › Nodes](../../GDD/06_Balancing/Exploration.md#nodes) |

---

## Unity C# Reference Code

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
                !interactor.HandsEmpty ? BlockedReason.HandsFull
                : _strikeProgress.CanJoin(interactor.PlayerId) ? BlockedReason.None
                : BlockedReason.Busy;
            string verb = _definition.Tool == HarvestTool.Pickaxe ? "verb.mine" : "verb.chop";
            buffer[0] = new InteractionOption(OptionHarvest, InteractionTrigger.Hold, verb, blocked);
            return 1;
        }

        public bool Begin(byte optionId, IInteractor interactor) =>
            optionId == OptionHarvest && !_isHarvested && interactor.HandsEmpty &&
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
            OnHarvested?.Invoke(transform.position, _dropBuffer); // the spawner creates WorldItem pickups

            Destroy(gameObject);             // a host-side Destroy of a networked object is a despawn
        }
    }
}
```

- The helper rules (who may join, how helpers speed the work up) come from `HoldProgress` in [Interaction](../Interaction/_Interaction_Module.md#unity-c-reference-code); the node only says that one completed cycle is one strike.
- Progress on a node is its hit count, which is kept for the lifetime of the realm, so the hold itself needs no retention.

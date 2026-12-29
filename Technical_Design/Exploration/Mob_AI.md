---
id: Mob_AI
type: topic
module: Exploration
status: Draft
---

# Mob AI: Beasts and Guardians

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [_Mob_Roster](../../GDD/03_Entities/Mobs/_Mob_Roster.md) · [M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md) (beast zones)

This topic covers Elemental Beasts and Apex Guardians, and the director that owns all creatures of a realm. Minor Fauna are the [Horde](Horde.md).

**Contents:** [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Unity C# Reference Code](#unity-c-reference-code)

---

## Technical Specifications

- **Health and damage:** Beasts and guardians have a `Health`. A `CreatureTarget` beside it makes them an `ITarget` with armour, traits and statuses ([_Combat_Module › Targets](../Combat/_Combat_Module.md#targets)), and replicates the status mask.
- **Statuses:** `CreatureTarget` turns Chill into the agent's speed, Shock into a halt, and lowers the damage of `MobStrike` and `GuardianStrike` by Quell.
- **Numbers:** at most eight beasts and one guardian per realm; helpers a guardian calls are horde mobs or beasts, by their definition.
- **Movement:** `NavMeshAgent` on a NavMesh baked per realm scene.
- **Loot:** each creature has a `MobInventory` on its prefab ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). `MobDirector` fills its `LootSlots` when the creature spawns, with what `DropRoller` rolls from the drop table and the realm's drop stream. A guardian holds its catalyst ([_Mob_Roster › The Mob Inventory](../../GDD/03_Entities/Mobs/_Mob_Roster.md#the-mob-inventory)).
- **Letter guarantee:** if the first kill for an active letter does not hold the ingredient, it is added to the loot slots at death, as in the [Horde](Horde.md#waves).
- **Death:** `MobInventory.DropLoot` puts the units into the realm's `SceneInventory`, marked `AutoCollect` as those of a node ([Resource_Nodes › Technical Specifications](Resource_Nodes.md#technical-specifications)).
- **Performance:** Decisions run at 10 Hz, staggered across mobs; ≤ 0.3 ms AI cost per realm.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Director-ticked FSM with strategies, shared attack patterns and a guardian phase controller

**Key statements**
- Each mob has one `MobBrain`, a state machine `Idle → Chase/Reposition → Telegraph → Attack → Recover`, with a dormant state for ambushers.
- Archetype behaviour is an `IMobArchetype` strategy chosen from the definition; `MobBrain` never branches on the archetype. Strategies are stateless: per-mob state stays in the brain.
- `MobDirector` owns the loop and ticks the brains in time slices, so AI cost is bounded and measured in one place.
- The director passes each brain the prey of the realm (`IPrey`: players and rigs), so mobs do not query physics to find targets.
- A mob's attack is an `AttackPatternDefinition` (range and timings) that several mobs can share; damage stays in the mob definition.
- An Apex Guardian is a phase controller, `GuardianBrain`, over a `GuardianDefinition`: an ordered list of phases, each starting at a share of health, with its own attacks, speed and summoned mobs. A `GuardianAttackDefinition` marks the ground that will be hit.
- Realm Pressure is a pure `PressureModel`, used by the `WaveDirector` of the [Horde](Horde.md#waves). Zones, waves, pressure and scheduling are separate collaborators; the director must not absorb their logic.
- `MobDirector.Spawn(definition, position)` is the one door for all creatures: Minor Fauna go to the realm's `HordeSystem`, the rest becomes a `MobBrain`.

**Key decisions**
- Beasts are few and have one attack each, so a data-driven state machine fits.
- The host simulates up to four realms, so AI must be schedulable from one place ([Performance_Architecture §2](../Architectures/Performance_Architecture.md#2-the-host-is-the-bottleneck)).
- With at most four players, a player list is cheaper and more predictable than a physics query per mob.
- Apex Guardians need phases, which a data-driven phase controller provides without a new dependency.

### Rejected

- **Approach A — Data-driven FSM where each mob updates itself:** AI cost cannot be sliced or capped in one place, and guardians are not covered.
- **Approach B — Behaviour trees:** overkill for simple mobs, and no library is in the stack. It is the fallback if a guardian outgrows the phase controller.

---

## Networking

- AI runs only on the host. Mob transforms replicate at 10–20 Hz with interpolation; state changes (telegraph start, attack, death) replicate as events so clients play telegraphs on time.
- Hits on mobs are resolved by the host combat code.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MobDefinition` | max health, armour, `IsBig`, attack damage, speed, aggro radius, drop table | [Combat › Mobs](../../GDD/06_Balancing/Combat.md#mobs) |
| `AttackPatternDefinition` | range, telegraph and recover timings | [Combat › Mob Attacks](../../GDD/06_Balancing/Combat.md#mob-attacks) |
| `GuardianDefinition`, `GuardianAttackDefinition` | health per player, wake distance, phase thresholds, warning times | [Combat › Apex Guardians](../../GDD/06_Balancing/Combat.md#apex-guardians) |
| `MobSpawnTable` | active beast zones, group sizes, ambusher chance | [Exploration › Mobs](../../GDD/06_Balancing/Exploration.md#mobs) |

---

## Unity C# Reference Code

**Status**
- `MobDirector` still rolls the drops when a mob dies. In the design they are rolled when it spawns and lie in its `MobInventory` until it dies.
- The sample predates the horde. Superseded in it: the archetypes `Swarm` and `Ambusher` and the wandering spawns with their fields in `MobSpawnTable` (now `WaveDirector`, `PressureSettings` and `IHordeBehaviour` in [Horde](Horde.md)); `MobDefinition` gains `Armour`, `IsBig` and `Behaviour`.
- The guardian classes (`GuardianBrain`, `GuardianDefinition`, `GuardianAttackDefinition`) are not in the sample yet. Its comment that guardian phases share `AttackPatternDefinition` is superseded.

### Data

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Exploration
{
    public enum MobCategory { MinorFauna, ElementalBeast, ApexGuardian }
    public enum MobArchetype { Chaser, Ranged, Swarm, Ambusher }

    /// <summary>One telegraphed attack. Shared by mobs and by guardian phases.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Exploration/Attack Pattern")]
    public class AttackPatternDefinition : ScriptableObject
    {
        [field: SerializeField] public float Range { get; private set; }
        [field: SerializeField] public float TelegraphTime { get; private set; }
        [field: SerializeField] public float AttackTime { get; private set; }
        [field: SerializeField] public float RecoverTime { get; private set; }
    }

    [CreateAssetMenu(menuName = "Armotheca/Exploration/Mob Definition")]
    public class MobDefinition : ScriptableObject
    {
        [SerializeField] private List<DropEntry> _drops = new();
        [SerializeField] private List<string> _providesMaterialIds = new();

        [field: SerializeField] public string MobId { get; private set; }               // "BrambleStalker"
        [field: SerializeField] public MobBrain Prefab { get; private set; }
        [field: SerializeField] public MobCategory Category { get; private set; }
        [field: SerializeField] public MobArchetype Archetype { get; private set; }
        [field: SerializeField, Min(1)] public int MaxHealth { get; private set; }
        [field: SerializeField, Min(0)] public int AttackDamage { get; private set; }
        [field: SerializeField] public float MoveSpeed { get; private set; }
        [field: SerializeField] public float AggroRadius { get; private set; }
        [field: SerializeField] public bool Staggerable { get; private set; }
        [field: SerializeField] public AttackPatternDefinition Attack { get; private set; }

        public IReadOnlyList<DropEntry> Drops => _drops;
        public IReadOnlyList<string> ProvidesMaterialIds => _providesMaterialIds;
    }

    [Serializable]
    public struct MobGroupEntry
    {
        public MobDefinition Mob;
        public int MinCount;
        public int MaxCount;
        [Min(0f)] public float Weight;
    }

    /// <summary>Values come from Exploration › Mobs and Exploration › Realm Pressure.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Exploration/Mob Spawn Table")]
    public class MobSpawnTable : ScriptableObject
    {
        [SerializeField] private List<MobGroupEntry> _outerGroups = new();
        [SerializeField] private List<MobGroupEntry> _deepGroups = new();

        [field: SerializeField, Range(0f, 1f)] public float ActiveZoneFraction { get; private set; }

        [field: Header("Realm Pressure")]
        [field: SerializeField] public float PressureLevelSeconds { get; private set; }   // occupied time per level
        [field: SerializeField] public float BaseSpawnInterval { get; private set; }
        [field: SerializeField] public float SpawnIntervalStepPerLevel { get; private set; }
        [field: SerializeField] public float MinSpawnInterval { get; private set; }
        [field: SerializeField] public int BaseMaxAlive { get; private set; }
        [field: SerializeField] public int MaxAlivePerLevel { get; private set; }
        [field: SerializeField] public int HardMaxAlive { get; private set; }             // performance cap
        [field: SerializeField] public int DeepInOuterFromLevel { get; private set; }

        public IReadOnlyList<MobGroupEntry> OuterGroups => _outerGroups;
        public IReadOnlyList<MobGroupEntry> DeepGroups => _deepGroups;
    }

    public class MobSpawnZone : MonoBehaviour
    {
        public RealmBand Band;
        public float Radius = 3f;

        public Vector3 RandomPoint(System.Random rng)
        {
            double a = rng.NextDouble() * Math.PI * 2, r = Math.Sqrt(rng.NextDouble()) * Radius;
            return transform.position + new Vector3((float)(Math.Cos(a) * r), 0f, (float)(Math.Sin(a) * r));
        }
    }
}
```

### Rules: Pressure and Archetypes

```csharp
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Combat;

namespace Armotheca.Exploration
{
    /// <summary>Realm Pressure as a pure model: rises with occupied time and never resets within a realm instance.</summary>
    public sealed class PressureModel
    {
        private readonly MobSpawnTable _table;
        private float _occupiedSeconds;

        public PressureModel(MobSpawnTable table) => _table = table;

        public int Level { get; private set; }
        public float SpawnInterval => Mathf.Max(_table.MinSpawnInterval, _table.BaseSpawnInterval - _table.SpawnIntervalStepPerLevel * Level);
        public int MaxAlive => Mathf.Min(_table.HardMaxAlive, _table.BaseMaxAlive + _table.MaxAlivePerLevel * Level);
        public bool DeepAllowedInOuter => Level >= _table.DeepInOuterFromLevel;

        /// <summary>Call only while the realm is occupied. Returns true when the level changed.</summary>
        public bool Advance(float deltaSeconds)
        {
            _occupiedSeconds += deltaSeconds;
            int level = Mathf.FloorToInt(_occupiedSeconds / _table.PressureLevelSeconds);
            if (level == Level) return false;
            Level = level;
            return true;
        }
    }

    /// <summary>A player as mobs see it. The director builds the list once per tick; mobs never query physics for targets.</summary>
    public readonly struct PlayerSnapshot
    {
        public readonly Health Target;
        public readonly Vector3 Position;   // sampled when the list was built

        public PlayerSnapshot(Health target, Vector3 position)
        {
            Target = target;
            Position = position;
        }
    }

    public enum MobIntentKind : byte { Idle, MoveTo, Telegraph }

    public readonly struct MobIntent
    {
        public readonly MobIntentKind Kind;
        public readonly int TargetIndex;      // index into the player list; -1 for none
        public readonly Vector3 Destination;

        public MobIntent(MobIntentKind kind, int targetIndex = -1, Vector3 destination = default)
        {
            Kind = kind;
            TargetIndex = targetIndex;
            Destination = destination;
        }
    }

    /// <summary>What differs between archetypes: how a mob chooses its next action. Stateless; per-mob state stays in MobBrain.</summary>
    public interface IMobArchetype
    {
        bool StartsDormant { get; }
        MobIntent Decide(MobDefinition definition, Vector3 position, IReadOnlyList<PlayerSnapshot> players);
    }

    /// <summary>Closes in on the nearest living player in aggro range and attacks when in range.</summary>
    public class ChaserArchetype : IMobArchetype
    {
        public virtual bool StartsDormant => false;
        protected virtual float AttackDistance(MobDefinition definition) => definition.Attack.Range;

        public MobIntent Decide(MobDefinition definition, Vector3 position, IReadOnlyList<PlayerSnapshot> players)
        {
            int best = -1;
            float bestSqr = definition.AggroRadius * definition.AggroRadius;
            for (int i = 0; i < players.Count; i++)
            {
                if (!players[i].Target.IsAlive) continue;
                float sqr = (players[i].Position - position).sqrMagnitude;
                if (sqr <= bestSqr) { bestSqr = sqr; best = i; }
            }
            if (best < 0) return new MobIntent(MobIntentKind.Idle);

            float attackDistance = AttackDistance(definition);
            return bestSqr <= attackDistance * attackDistance
                ? new MobIntent(MobIntentKind.Telegraph, best)
                : new MobIntent(MobIntentKind.MoveTo, best, players[best].Position);
        }
    }

    /// <summary>Attacks from a little inside its maximum range instead of closing in fully.</summary>
    public sealed class RangedArchetype : ChaserArchetype
    {
        private const float RangeFactor = 0.8f;
        protected override float AttackDistance(MobDefinition definition) => definition.Attack.Range * RangeFactor;
    }

    /// <summary>Waits dormant next to a node until woken, then behaves as a chaser.</summary>
    public sealed class AmbusherArchetype : ChaserArchetype
    {
        public override bool StartsDormant => true;
    }

    public static class MobArchetypes
    {
        private static readonly IMobArchetype Chaser = new ChaserArchetype();
        private static readonly IMobArchetype Ranged = new RangedArchetype();
        private static readonly IMobArchetype Ambusher = new AmbusherArchetype();

        /// <summary>The only place that maps the data enum to behaviour. A new archetype adds one class and one case.</summary>
        public static IMobArchetype For(MobArchetype archetype) => archetype switch
        {
            MobArchetype.Ranged => Ranged,
            MobArchetype.Ambusher => Ambusher,
            _ => Chaser,   // Chaser and Swarm decide alike; swarms differ by group size in the spawn table
        };
    }
}
```

### Brain and Director

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.AI;
using VContainer;
using Armotheca.Core;
using Armotheca.Combat;

namespace Armotheca.Exploration
{
    /// <summary>
    /// One mob's state machine. Has no Update: the director calls Think (time-sliced decisions) and Advance (timers).
    /// Runs on the host only.
    /// </summary>
    [RequireComponent(typeof(NavMeshAgent), typeof(Health))]
    public class MobBrain : MonoBehaviour
    {
        private enum State : byte { Dormant, Idle, Chase, Telegraph, Attack, Recover, Dead }

        private const float RangeTolerance = 1.1f;   // rolling out of range at the moment of impact avoids the hit

        private MobDefinition _definition;
        private IMobArchetype _archetype;
        private NavMeshAgent _agent;
        private Health _health;
        private uint _telegraphTicks, _attackTicks, _recoverTicks;
        private State _state;
        private uint _stateStartTick;
        private PlayerSnapshot _target;
        private ulong _networkId;                      // set when the mob spawns

        public MobDefinition Definition => _definition;
        public bool IsAlive => _state != State.Dead;

        public event Action<MobBrain> OnTelegraph;    // clients play wind-up VFX/SFX
        public event Action<MobBrain> OnDied;         // the director rolls drops and removes the mob

        public void Initialize(MobDefinition mobDefinition, IHostClock clock)
        {
            _definition = mobDefinition;
            _archetype = MobArchetypes.For(_definition.Archetype);
            _telegraphTicks = clock.ToTicks(_definition.Attack.TelegraphTime);
            _attackTicks = clock.ToTicks(_definition.Attack.AttackTime);
            _recoverTicks = clock.ToTicks(_definition.Attack.RecoverTime);

            _agent = GetComponent<NavMeshAgent>();
            _agent.speed = _definition.MoveSpeed;
            _health = GetComponent<Health>();
            _health.SetMax(_definition.MaxHealth);
            _health.OnDepleted += Die;
            _health.OnDamaged += HandleDamaged;

            Enter(_archetype.StartsDormant ? State.Dormant : State.Idle, clock.Tick);
        }

        /// <summary>Ambushers wake on the first strike of the node they guard, or when hit.</summary>
        public void Wake(uint tick) { if (_state == State.Dormant) Enter(State.Idle, tick); }

        /// <summary>Decision step, run for a slice of the mobs each tick.</summary>
        public void Think(IReadOnlyList<PlayerSnapshot> players, uint tick)
        {
            if (_state is not (State.Idle or State.Chase)) return;

            MobIntent intent = _archetype.Decide(_definition, transform.position, players);
            switch (intent.Kind)
            {
                case MobIntentKind.Idle:
                    _agent.ResetPath();
                    Enter(State.Idle, tick);
                    break;

                case MobIntentKind.MoveTo:
                    _agent.SetDestination(intent.Destination);
                    Enter(State.Chase, tick);
                    break;

                case MobIntentKind.Telegraph:
                    _target = players[intent.TargetIndex];
                    _agent.ResetPath();
                    Enter(State.Telegraph, tick);
                    OnTelegraph?.Invoke(this);
                    break;
            }
        }

        /// <summary>Timer step, run for every mob each tick.</summary>
        public void Advance(uint tick)
        {
            uint elapsed = tick - _stateStartTick;
            switch (_state)
            {
                case State.Telegraph when elapsed >= _telegraphTicks: Enter(State.Attack, tick); break;
                case State.Attack when elapsed >= _attackTicks: ResolveAttack(tick); Enter(State.Recover, tick); break;
                case State.Recover when elapsed >= _recoverTicks: Enter(State.Idle, tick); break;
            }
        }

        private void ResolveAttack(uint tick)
        {
            // Melee: the hit lands only if the target is still in range at the moment of impact.
            // Ranged archetypes launch a slow projectile here instead.
            if (_target.Target == null || !_target.Target.IsAlive) return;
            Vector3 to = _target.Target.transform.position - transform.position;
            if (to.magnitude > _definition.Attack.Range * RangeTolerance) return;

            _target.Target.ApplyDamage(new DamageInfo(_definition.AttackDamage, transform.position + to, to.normalized,
                                                     _networkId, Team.Mob, tick));
        }

        private void HandleDamaged(DamageInfo info)
        {
            if (_state == State.Dormant) Wake(info.Tick);
            else if (_definition.Staggerable && _state == State.Telegraph) Enter(State.Recover, info.Tick); // hits interrupt small mobs
        }

        private void Die()
        {
            _state = State.Dead;
            _agent.enabled = false;
            _health.OnDepleted -= Die;
            _health.OnDamaged -= HandleDamaged;
            OnDied?.Invoke(this);
        }

        private void Enter(State next, uint tick) { _state = next; _stateStartTick = tick; }
    }

    /// <summary>
    /// Host-side owner of one realm's mobs: population, wandering spawns under Realm Pressure, and the AI loop.
    /// A scene object of the realm, so it unloads with it.
    /// </summary>
    public class MobDirector : MonoBehaviour
    {
        private const int ThinkSlices = 3;            // 30 Hz tick, 10 Hz decisions: a third of the mobs think each tick
        private const float DeathLingerSeconds = 1.5f; // lets the death animation play before the despawn

        [Inject] private IHostClock _clock;

        private readonly List<MobBrain> _alive = new();
        private readonly List<string> _dropBuffer = new();
        private MobSpawnTable _table;
        private IReadOnlyList<MobSpawnZone> _zones;
        private System.Random _rng;
        private System.Random _dropRng;
        private PressureModel _pressure;
        private float _spawnTimer;
        private bool _occupied;

        public int PressureLevel => _pressure?.Level ?? 0;
        public event Action<int> OnPressureLevelChanged;              // HUD distortion + audio cue
        public event Action<Vector3, List<string>> OnDropsRolled;     // they are dropped into the realm's SceneInventory

        public void Begin(MobSpawnTable spawnTable, IReadOnlyList<MobSpawnZone> spawnZones, System.Random mobRng,
                          System.Random dropStream, ISet<string> requiredMaterials)
        {
            _table = spawnTable;
            _zones = spawnZones;
            _rng = mobRng;
            _dropRng = dropStream;
            _pressure = new PressureModel(_table);
            InitialPopulate(requiredMaterials);
        }

        public void SetOccupied(bool value) => _occupied = value;

        /// <summary>Called every host tick with the players currently in this realm.</summary>
        public void HostTick(uint tick, IReadOnlyList<PlayerSnapshot> players)
        {
            // AI loop: every mob advances its timers; one slice of them decides.
            for (int i = 0; i < _alive.Count; i++) _alive[i].Advance(tick);
            for (int i = (int)(tick % ThinkSlices); i < _alive.Count; i += ThinkSlices) _alive[i].Think(players, tick);

            if (!_occupied) return; // pressure and wandering spawns pause while the realm is empty

            if (_pressure.Advance(_clock.TickSeconds)) OnPressureLevelChanged?.Invoke(_pressure.Level);

            _spawnTimer += _clock.TickSeconds;
            if (_spawnTimer < _pressure.SpawnInterval) return;
            _spawnTimer = 0f;
            if (_alive.Count >= _pressure.MaxAlive) return;

            MobSpawnZone zone = _zones[_rng.Next(_zones.Count)];
            if (zone.Band == RealmBand.Apex) return;

            bool deep = zone.Band == RealmBand.Deep || (_pressure.DeepAllowedInOuter && _rng.NextDouble() < 0.5);
            SpawnGroup(PickWeighted(deep ? _table.DeepGroups : _table.OuterGroups), zone);
        }

        private void InitialPopulate(ISet<string> required)
        {
            var missing = new HashSet<string>(required);
            foreach (MobSpawnZone zone in _zones)
            {
                if (zone.Band == RealmBand.Apex) continue;
                IReadOnlyList<MobGroupEntry> groups = zone.Band == RealmBand.Outer ? _table.OuterGroups : _table.DeepGroups;

                // Letter guarantee: force a group that provides a still-missing required material.
                bool forced = TryFindProvider(groups, missing, out MobGroupEntry group);
                if (!forced && _rng.NextDouble() >= _table.ActiveZoneFraction) continue;
                if (!forced) group = PickWeighted(groups);

                foreach (string id in group.Mob.ProvidesMaterialIds) missing.Remove(id);
                SpawnGroup(group, zone);
            }
        }

        private void SpawnGroup(MobGroupEntry group, MobSpawnZone zone)
        {
            int count = _rng.Next(group.MinCount, group.MaxCount + 1);
            for (int i = 0; i < count && _alive.Count < _pressure.MaxAlive; i++)
            {
                // A host-side Instantiate of a networked prefab is a network spawn (ServerStrict); production pools it.
                MobBrain mob = Instantiate(group.Mob.Prefab, zone.RandomPoint(_rng), Quaternion.identity, zone.transform);
                mob.Initialize(group.Mob, _clock);
                mob.OnDied += HandleMobDied;
                _alive.Add(mob);
            }
        }

        private void HandleMobDied(MobBrain mob)
        {
            mob.OnDied -= HandleMobDied;
            _alive.Remove(mob);

            _dropBuffer.Clear();
            DropRoller.Roll(mob.Definition.Drops, _dropRng, _dropBuffer);
            OnDropsRolled?.Invoke(mob.transform.position, _dropBuffer);

            Destroy(mob.gameObject, DeathLingerSeconds);
        }

        private static bool TryFindProvider(IReadOnlyList<MobGroupEntry> groups, ISet<string> missing, out MobGroupEntry result)
        {
            foreach (MobGroupEntry group in groups)
                foreach (string id in group.Mob.ProvidesMaterialIds)
                    if (missing.Contains(id)) { result = group; return true; }
            result = default;
            return false;
        }

        private MobGroupEntry PickWeighted(IReadOnlyList<MobGroupEntry> groups)
        {
            float total = 0f;
            foreach (MobGroupEntry g in groups) total += g.Weight;
            double roll = _rng.NextDouble() * total;
            foreach (MobGroupEntry g in groups) { roll -= g.Weight; if (roll <= 0d) return g; }
            return groups[groups.Count - 1];
        }
    }
}
```

- The player list passed to `HostTick` holds the players inside this realm; the door already tracks them ([Door_Instances](Door_Instances.md)).

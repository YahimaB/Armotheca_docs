---
id: Mob_AI
type: topic
module: Exploration
status: Draft
---

# Mob AI & Spawning

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [_Mob_Roster](../../GDD/03_Entities/Mobs/_Mob_Roster.md) · [M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md) · [M_Realm_Pressure](../../GDD/02_Systems/Exploration/M_Realm_Pressure.md) · **Related:** [_Combat_Module](../Combat/_Combat_Module.md) · [Realm_Loading](Realm_Loading.md)

---

## Technical Specifications

- **Mob definition:** `MobDefinition` (SO): mob ID, prefab, category, archetype, max health, attack damage, move speed, aggro radius, staggerable flag, attack pattern, drop table, provided material IDs. `AttackPatternDefinition` (SO): range and telegraph / attack / recover timings, shared between mobs.
- **Health & damage:** Uses the shared `Health` / `IDamageable` from [Combat](../Combat/_Combat_Module.md). Mob attacks deal fixed `AttackDamage` from data.
- **AI:** Lightweight finite state machine per mob (`Idle → Chase/Reposition → Telegraph → Attack → Recover`), driven by archetype. Movement on a baked NavMesh per realm scene (`NavMeshAgent`).
- **Spawning:** `MobDirector` populates spawn zones on realm load, then runs wandering spawns driven by **Realm Pressure**.
- **Realm Pressure:** Integer level that rises with *occupied* time (paused while the realm is empty during the entry window) and never resets within a realm instance. Each level shortens the wandering spawn interval and raises the alive cap up to a hard cap; from a set level, Outer zones may draw from the Deep group table. Values: [Exploration › Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure).
- **Ambushers:** Spawned dormant next to nodes; wake on the node's first `OnStruck`.
- **Drops:** On death, roll the drop table with the realm RNG and spawn `WorldItem` pickups.
- **Performance:** AI ticks at 10 Hz (staggered across mobs); target ≤ 0.5 ms total AI cost at the 20-mob hard cap (high Realm Pressure).

---

## Architecture & Implementation Approaches

### Approach A: Data-Driven FSM with Archetype Strategies

**Key statements**
- One `MobBrain` component per mob.
- Behaviour differences live in small `IMobArchetype` strategies (Chaser, Ranged, Swarm, Ambusher).
- Each mob updates its own state machine and finds its own target.

**Pros**
- New mobs are mostly data.
- Archetypes are reusable across realms.

**Cons**
- Every mob has its own `Update` and its own physics query for targets, so AI cost cannot be sliced or capped in one place.
- Attack timings are fields of each mob definition and cannot be shared between mobs or with guardians.
- The approach does not cover Apex Guardians.

### Approach B: Behaviour Trees

**Key statements**
- Mob behaviour is authored as a tree of conditions and actions.

**Pros**
- Expressive for complex bosses.

**Cons**
- Overkill for simple mobs; reserve for Apex Guardians if needed.
- No behaviour tree library is in the stack, so one would have to be added or written.

### Approach C: Director-Ticked FSM with Strategies, Shared Attack Patterns and a Guardian Phase Controller

**Key statements**
- The state machine of Technical Specifications stays (`Idle → Chase/Reposition → Telegraph → Attack → Recover`), with an explicit dormant state for ambushers.
- Archetype behaviour is an `IMobArchetype` strategy object chosen from the definition; `MobBrain` never branches on the archetype.
- `MobDirector` owns the loop: it ticks the brains in time slices at the AI rate.
- The director passes each brain a snapshot of the players in the realm, so mobs do not query physics to find targets.
- An attack is an `AttackPatternDefinition` (telegraph, timing, shape) referenced by mob definitions; damage stays in the mob definition.
- Regular mobs and guardians share attack patterns.
- An Apex Guardian is a phase controller: an ordered list of phases in data, each a set of attack patterns and a condition for moving on.
- Realm Pressure is a pure `PressureModel`; spawning and scheduling are separate collaborators of the director.

**Pros**
- AI cost is bounded and measured in one loop.
- Target selection iterates at most four players.
- A new archetype is one class.
- Guardians reuse mob attacks and need no new library.
- The pressure rule is testable in EditMode.

**Cons**
- The director coordinates scheduler, pressure and spawning and must not absorb their logic.
- Strategies must keep per-mob state in the brain, not in themselves.
- A phase controller is less expressive than a behaviour tree for a boss with many conditional behaviours.
- More definition types.

### Selected: Approach C

**Key decisions**
- Regular mobs are simple and numerous, so a data-driven state machine fits and a behaviour tree does not pay off.
- The host simulates up to four realms, so AI must be schedulable from one place ([Performance_Architecture §2](../Architectures/Performance_Architecture.md#2-the-host-is-the-bottleneck)).
- With at most four players, a player list is cheaper and more predictable than a physics query per mob.
- Apex Guardians need phases, which a data-driven phase controller provides without a new dependency.
- A behaviour tree (Approach B) remains the fallback if the first guardian outgrows the phase controller.

---

## Networking

- AI runs only on the host. Mob transforms replicate at 10–20 Hz with interpolation; state changes (telegraph start, attack, death) replicate as events so clients play telegraphs on time.
- Hits on mobs are resolved by the host combat code.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MobDefinition` | max health, attack damage | [Combat › Mobs](../../GDD/06_Balancing/Combat.md#mobs) (not yet defined) |
| `MobDefinition` | speed, aggro radius, drop table | Not yet defined |
| `AttackPatternDefinition` | range, telegraph / attack / recover timings | Not yet defined |
| `MobSpawnTable` | active zones per band | [Exploration › Mobs](../../GDD/06_Balancing/Exploration.md#mobs) |
| `MobSpawnTable` | pressure step, wandering interval, alive cap, deep-in-outer level | [Exploration › Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure) |

---

## Unity C# Reference Code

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
        public event Action<Vector3, List<string>> OnDropsRolled;     // the spawner creates WorldItem pickups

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

- An Apex Guardian uses the same `AttackPatternDefinition` assets through a phase controller instead of `MobBrain`; its data shape is fixed when the first guardian is designed (see Open Technical Questions).
- The player list passed to `HostTick` holds the players inside this realm; the door already tracks them ([Door_Instances](Door_Instances.md)).

---

## Open Technical Questions

- Phase conditions and attack sets of the first Apex Guardian (needs its GDD entity); decide then whether the phase controller is enough or Approach B is needed.
- Prefix and folder for `AttackPatternDefinition` in [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects).

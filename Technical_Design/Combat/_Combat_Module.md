---
id: _Combat_Module
type: module
module: Combat
namespace: Armotheca.Combat
status: Draft
---

# Combat Module

> **Design:** [_Combat_System](../../GDD/02_Systems/Combat/_Combat_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Sword_Swing](../../GDD/02_Systems/Combat/M_Sword_Swing.md) | [Technical Specifications](#technical-specifications) — sword hit detection, `SwordSwingProfile` |
| [M_Magic_Orb](../../GDD/02_Systems/Combat/M_Magic_Orb.md) | [Technical Specifications](#technical-specifications) — orb projectile, `MagicOrbProfile` |
| [M_Health_And_Downed](../../GDD/02_Systems/Combat/M_Health_And_Downed.md) | [Player Downed Flow](#player-downed-flow-host); `Health` |
| [E_Sword](../../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md) | [Architecture](#architecture--implementation-approaches) — `IAttack` per category, created by its profile |

---

## Technical Specifications

- **Damage source:** Every hit deals the attacker weapon's `BaseDamage` (integer). No quality, element or other modifiers are applied at this stage (see [Weapon Crafting](../Crafting/_Crafting_Module.md)).
- **Attack profiles vs weapon stats:** Timing, reach and projectile parameters are **attack profile** data defined once per weapon category (`SwordSwingProfile`, `MagicOrbProfile`). They are not per-weapon stats and do not vary between crafted weapons.
- **Sword hit detection:** During the active window, an arc test (`OverlapSphereNonAlloc` + angle filter) runs each physics step; a per-swing `HashSet` prevents hitting the same target twice.
- **Orb projectile:** All orbs of a realm are integrated by one `OrbSystem` from their spawn tick and direction, with a `SphereCast` per step on the host; an orb ends on the first `IDamageable` or environment hit, or at max range. Visuals are pooled.
- **Health:** `Health` component implements `IDamageable`; invulnerability windows (roll, post-hit, downed) are `IDamageGate`s added to it; team membership is a separate `TeamMember` component.
- **Performance budget:** ≤ 40 active orbs and ≤ 20 mobs per realm (Realm Pressure hard cap) with no GC allocations in combat loops (pooling, NonAlloc queries).

---

## Architecture & Implementation Approaches

### Approach A: Profile ScriptableObjects + Attack Executors

**Key statements**
- `AbstractAttackProfile` subclasses hold timing data.
- `PlayerCombatController` picks the executor from the equipped weapon's category.
- Animations follow the profile timings; animation events are used only for VFX/SFX.

**Pros**
- Adding a new attack type is a new profile + executor.
- Designers tune timings in data.
- Hit timing does not depend on animation assets.

**Cons**
- Two small class hierarchies to maintain.
- The controller selects the executor by category, so each new attack type also edits the controller.
- Executors share no interface.
- `Health` also decides faction and invulnerability, and accepts only one external invulnerability source.
- Each orb simulates itself and applies damage, which does not separate host hit resolution from client visuals.

### Approach B: Animation-Event-Driven Hit Windows

**Key statements**
- Hit windows are opened and closed by animation events.

**Pros**
- Perfect sync with animation.

**Cons**
- Logic depends on animation assets.
- Harder to unit test and to run on a headless host.
- A host that does not animate characters it is not showing would miss hits.

### Approach C: Profiles as Attack Factories, Damage Gates and One Orb System

**Key statements**
- Each `AbstractAttackProfile` creates its own attack object through `CreateAttack`.
- Every attack implements `IAttack` (`Begin`, `Tick`, `Cancel`) and runs on host ticks.
- `PlayerCombatController` holds the current `IAttack` and never branches on weapon category.
- The component gathers hit candidates with non-allocating queries and passes them to the attack; the attack decides who is hit.
- `Health` owns hit points and the depleted transition only.
- Invulnerability is a list of `IDamageGate`s (roll, post-hit window, downed); a hit lands only if every gate allows it.
- Team membership is its own small component; hostility is a comparison of teams.
- One `OrbSystem` per realm integrates all active orbs from their spawn tick and direction.
- On the host the `OrbSystem` resolves hits; on every peer it drives pooled orb visuals.
- Animations follow the profile timings; animation events are used only for VFX/SFX.

**Pros**
- A new attack type is a profile and an attack class, with no edits elsewhere.
- Attack timing and chain logic are testable in EditMode.
- Any number of invulnerability sources can coexist.
- Host resolution and client visuals share one flight calculation but have separate responsibilities.
- One loop over all orbs is the place to cap, profile and later batch them.

**Cons**
- More types than Approach A (attack interface, gates, team, orb system).
- Gate evaluation order must be defined and tested.
- Attacks receive query results instead of querying, which adds plumbing in the component.

### Selected: Approach C

**Key decisions**
- Hit timing must be tick-based data, which rules out Approach B.
- New weapon categories must not require edits to the controller.
- Roll, post-hit and downed invulnerability overlap, so a single callback is not enough.
- The Networking section already requires orbs to be events with deterministic local flight, which needs one simulation shared by host and clients.
- The damage rule itself is unchanged: a hit deals the weapon's base damage (Technical Specifications).

---

## Networking

- **Host-authoritative damage:** Clients call a `[ServerRpc] RequestAttack(aimDirection)`; the host runs hit detection and applies damage. The attacking client plays the swing/cast animation immediately for responsiveness; the other clients see the attack through a cosmetic `[ObserversRpc]`.
- **Orbs:** Replicated as an `[ObserversRpc]` spawn event (origin, direction, tick) with deterministic flight on every client; only the host resolves hits. Preferred over spawning a networked object per orb for bandwidth.
- **Health:** `SyncVar<int>` on the mob/player `NetworkBehaviour`, with `onChanged` callbacks for UI and hit flashes. The downed state is a `SyncVar` too.
- **Lag compensation:** Not used initially. If host-side hit detection feels unfair to remote players, use PurrNet's collider rollback module (free) to test hits against where targets were at the attacker's tick.
- **Invulnerability checks** use host time and replicated roll start time.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `SwordSwingProfile` | chain length, timings, arc, reach, chain window | [Combat › Sword Swing](../../GDD/06_Balancing/Combat.md#sword-swing) |
| `MagicOrbProfile` | cast time, cooldown, speed, range, aim cone | [Combat › Magic Orb](../../GDD/06_Balancing/Combat.md#magic-orb) |
| `Health` (player) | max health, post-hit invulnerability, bleed-out, revive | [Combat › Health and Downed](../../GDD/06_Balancing/Combat.md#health-and-downed) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnDamaged` | A hit lands | Hit flash, HUD, audio |
| `OnDepleted` | Health reaches 0 | Downed flow (players), death and drops (mobs) |
| `OrbSystem.OnOrbEnded` | An orb hits something or reaches its range | Impact VFX, audio |

---

## Unity C# Reference Code

### Damage, Health and Gates

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

namespace Armotheca.Combat
{
    public enum Team : byte { Player, Mob }

    /// <summary>Which side an object fights for. Friendly fire is off: only different teams are hostile.</summary>
    public class TeamMember : MonoBehaviour
    {
        [SerializeField] private Team _team;
        public Team Team => _team;
    }

    public readonly struct DamageInfo
    {
        public readonly int Amount;
        public readonly Vector3 HitPoint;
        public readonly Vector3 Direction;
        public readonly ulong SourceId;   // network ID of the attacker; can be replicated
        public readonly Team SourceTeam;
        public readonly uint Tick;        // host tick of the hit

        public DamageInfo(int amount, Vector3 hitPoint, Vector3 direction, ulong sourceId, Team sourceTeam, uint tick)
        {
            Amount = amount;
            HitPoint = hitPoint;
            Direction = direction;
            SourceId = sourceId;
            SourceTeam = sourceTeam;
            Tick = tick;
        }
    }

    public interface IDamageable
    {
        bool IsAlive { get; }
        Team Team { get; }

        /// <summary>Returns true if the hit landed.</summary>
        bool ApplyDamage(in DamageInfo info);
    }

    /// <summary>One reason a hit may not land. A hit lands only if no gate blocks it.</summary>
    public interface IDamageGate
    {
        bool Blocks(in DamageInfo info);
    }

    /// <summary>Hit points and the depleted transition. Nothing else. Host-authoritative; Current replicates.</summary>
    [RequireComponent(typeof(TeamMember))]
    public class Health : MonoBehaviour, IDamageable
    {
        [SerializeField] private int _maxHealth;   // Combat › Health and Downed (players), MobDefinition (mobs)

        private readonly List<IDamageGate> _gates = new();
        private TeamMember _team;

        public int Current { get; private set; }
        public int Max => _maxHealth;
        public bool IsAlive => Current > 0;
        public Team Team => _team.Team;

        public event Action<DamageInfo> OnDamaged;
        public event Action OnDepleted;

        private void Awake()
        {
            _team = GetComponent<TeamMember>();
            Current = _maxHealth;
        }

        public void AddGate(IDamageGate gate) => _gates.Add(gate);
        public void RemoveGate(IDamageGate gate) => _gates.Remove(gate);

        public void SetMax(int value, bool refill = true)
        {
            _maxHealth = value;
            if (refill) Current = _maxHealth;
        }

        public bool ApplyDamage(in DamageInfo info)
        {
            if (!IsAlive || info.SourceTeam == Team) return false;
            for (int i = 0; i < _gates.Count; i++)
                if (_gates[i].Blocks(info)) return false;

            Current = Mathf.Max(0, Current - info.Amount);
            OnDamaged?.Invoke(info);
            if (Current == 0) OnDepleted?.Invoke();
            return true;
        }

        public void Restore(float fraction) => Current = Mathf.Clamp(Mathf.RoundToInt(_maxHealth * fraction), 1, _maxHealth);
    }

    /// <summary>Short invulnerability after taking a hit. Subscribed to Health.OnDamaged by the player setup.</summary>
    public sealed class PostHitGate : IDamageGate
    {
        private readonly uint _windowTicks;
        private uint _lastHitTick;
        private bool _wasHit;

        public PostHitGate(uint windowTicks) => _windowTicks = windowTicks;

        public void RecordHit(DamageInfo info) { _lastHitTick = info.Tick; _wasHit = true; }
        public bool Blocks(in DamageInfo info) => _wasHit && info.Tick - _lastHitTick < _windowTicks;
    }

    /// <summary>Roll i-frames. The host evaluates them from the replicated roll start tick (see Movement).</summary>
    public sealed class RollGate : IDamageGate
    {
        private readonly Armotheca.Movement.PlayerMovementController _movement;

        public RollGate(Armotheca.Movement.PlayerMovementController movement) => _movement = movement;
        public bool Blocks(in DamageInfo info) => _movement.IsInvulnerable;
    }
}
```

### Attacks

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Combat
{
    /// <summary>A possible target found by the component's physics query.</summary>
    public readonly struct HitCandidate
    {
        public readonly IDamageable Target;
        public readonly Vector3 Position;
        public readonly Vector3 ClosestPoint;

        public HitCandidate(IDamageable target, Vector3 position, Vector3 closestPoint)
        {
            Target = target;
            Position = position;
            ClosestPoint = closestPoint;
        }
    }

    /// <summary>Everything an attack needs for one host tick. Built by PlayerCombatController.</summary>
    public readonly struct AttackFrame
    {
        public readonly uint Tick;
        public readonly Vector3 Origin;
        public readonly Vector3 Forward;
        public readonly int BaseDamage;          // from the equipped weapon
        public readonly ulong SourceId;
        public readonly Team SourceTeam;
        public readonly ArraySegment<HitCandidate> Candidates;

        public AttackFrame(uint tick, Vector3 origin, Vector3 forward, int baseDamage, ulong sourceId, Team sourceTeam,
                           ArraySegment<HitCandidate> candidates)
        {
            Tick = tick;
            Origin = origin;
            Forward = forward;
            BaseDamage = baseDamage;
            SourceId = sourceId;
            SourceTeam = sourceTeam;
            Candidates = candidates;
        }
    }

    /// <summary>A running attack of one weapon category. Plain C#, driven by host ticks.</summary>
    public interface IAttack
    {
        bool IsBusy(uint tick);
        bool TryStart(uint tick);            // start, or queue the next step of a chain
        void Cancel(uint tick);              // rolling cancels recovery and any queued step
        float QueryRadius(uint tick);        // > 0 while the attack needs hit candidates this tick
        void Tick(in AttackFrame frame);
    }

    /// <summary>Spawns orbs. Implemented by the realm's OrbSystem.</summary>
    public interface IOrbLauncher
    {
        void Launch(MagicOrbProfile profile, Vector3 origin, Vector3 direction, int damage, ulong sourceId, Team team, uint tick);
    }

    /// <summary>Timing data per weapon category. Each profile creates the attack that uses it (Factory Method).</summary>
    public abstract class AbstractAttackProfile : ScriptableObject
    {
        public abstract IAttack CreateAttack(IHostClock clock, IOrbLauncher orbs);
    }

    [CreateAssetMenu(menuName = "Armotheca/Combat/Sword Swing Profile")]
    public class SwordSwingProfile : AbstractAttackProfile
    {
        // Combat › Sword Swing
        [field: SerializeField] public float Windup { get; private set; }
        [field: SerializeField] public float Active { get; private set; }
        [field: SerializeField] public float Recovery { get; private set; }
        [field: SerializeField] public float ArcAngle { get; private set; }
        [field: SerializeField] public float Reach { get; private set; }
        [field: SerializeField] public int ChainLength { get; private set; }
        [field: SerializeField, Range(0f, 1f)] public float ChainInputWindowStart { get; private set; } // normalized swing time
        [field: SerializeField] public float MovementMultiplierDuringSwing { get; private set; }

        public override IAttack CreateAttack(IHostClock clock, IOrbLauncher orbs) => new SwordSwingAttack(this, clock);
    }

    [CreateAssetMenu(menuName = "Armotheca/Combat/Magic Orb Profile")]
    public class MagicOrbProfile : AbstractAttackProfile
    {
        // Combat › Magic Orb
        [field: SerializeField] public float CastTime { get; private set; }
        [field: SerializeField] public float Cooldown { get; private set; }
        [field: SerializeField] public float Speed { get; private set; }
        [field: SerializeField] public float MaxRange { get; private set; }
        [field: SerializeField] public float Radius { get; private set; }
        [field: SerializeField] public float AimAssistAngle { get; private set; }
        [field: SerializeField] public Transform OrbVisualPrefab { get; private set; } // local, pooled, not networked

        public override IAttack CreateAttack(IHostClock clock, IOrbLauncher orbs) => new MagicOrbAttack(this, clock, orbs);
    }

    public sealed class SwordSwingAttack : IAttack
    {
        private readonly SwordSwingProfile _profile;
        private readonly uint _windupTicks, _activeTicks, _swingTicks, _chainWindowTick;
        private readonly HashSet<IDamageable> _hitThisSwing = new();

        private uint _swingStart;
        private bool _swinging;
        private bool _queued;

        public int ChainIndex { get; private set; }

        public SwordSwingAttack(SwordSwingProfile profile, IHostClock clock)
        {
            _profile = profile;
            _windupTicks = clock.ToTicks(_profile.Windup);
            _activeTicks = clock.ToTicks(_profile.Active);
            _swingTicks = _windupTicks + _activeTicks + clock.ToTicks(_profile.Recovery);
            _chainWindowTick = (uint)(_swingTicks * _profile.ChainInputWindowStart);
        }

        public bool IsBusy(uint tick) => _swinging;   // cleared by Tick when the swing and its chain are over

        public bool TryStart(uint tick)
        {
            if (!IsBusy(tick)) { Begin(0, tick); return true; }

            if (tick - _swingStart >= _chainWindowTick && ChainIndex + 1 < _profile.ChainLength)
            {
                _queued = true;
                return true;
            }
            return false;
        }

        public void Cancel(uint tick)
        {
            if (_swinging && tick - _swingStart > _windupTicks + _activeTicks) _swinging = false; // only recovery is cancellable
            _queued = false;
        }

        public float QueryRadius(uint tick) => InActiveWindow(tick) ? _profile.Reach : 0f;

        public void Tick(in AttackFrame frame)
        {
            if (!_swinging) return;

            if (InActiveWindow(frame.Tick))
            {
                foreach (HitCandidate candidate in frame.Candidates)
                {
                    if (!candidate.Target.IsAlive || _hitThisSwing.Contains(candidate.Target)) continue;

                    Vector3 to = candidate.Position - frame.Origin;
                    if (Vector3.Angle(frame.Forward, to) > _profile.ArcAngle * 0.5f) continue;

                    _hitThisSwing.Add(candidate.Target);
                    candidate.Target.ApplyDamage(new DamageInfo(frame.BaseDamage, candidate.ClosestPoint, to.normalized,
                                                                frame.SourceId, frame.SourceTeam, frame.Tick));
                }
            }

            if (frame.Tick - _swingStart >= _swingTicks)
            {
                if (_queued) Begin(ChainIndex + 1, frame.Tick);
                else _swinging = false;
            }
        }

        private bool InActiveWindow(uint tick)
        {
            uint t = tick - _swingStart;
            return _swinging && t >= _windupTicks && t <= _windupTicks + _activeTicks;
        }

        private void Begin(int chainIndex, uint tick)
        {
            ChainIndex = chainIndex;
            _queued = false;
            _swinging = true;
            _swingStart = tick;
            _hitThisSwing.Clear();
        }
    }

    public sealed class MagicOrbAttack : IAttack
    {
        private readonly MagicOrbProfile _profile;
        private readonly IOrbLauncher _orbs;
        private readonly uint _castTicks, _cooldownTicks;

        private uint _castStart;
        private bool _casting;
        private bool _onCooldown;

        public MagicOrbAttack(MagicOrbProfile profile, IHostClock clock, IOrbLauncher orbs)
        {
            _profile = profile;
            _orbs = orbs;
            _castTicks = clock.ToTicks(_profile.CastTime);
            _cooldownTicks = clock.ToTicks(_profile.Cooldown);
        }

        public bool IsBusy(uint tick) => _casting || (_onCooldown && tick - _castStart < _castTicks + _cooldownTicks);

        public bool TryStart(uint tick)
        {
            if (IsBusy(tick)) return false;
            _casting = true;
            _castStart = tick;
            return true;
        }

        public void Cancel(uint tick) => _casting = false; // a cast interrupted before release launches nothing
        public float QueryRadius(uint tick) => 0f;        // the orb finds its own target in flight

        public void Tick(in AttackFrame frame)
        {
            if (!_casting || frame.Tick - _castStart < _castTicks) return;

            _casting = false;
            _onCooldown = true;
            _orbs.Launch(_profile, frame.Origin, frame.Forward, frame.BaseDamage, frame.SourceId, frame.SourceTeam, frame.Tick);
        }
    }
}
```

### Controller and Orb System

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;

namespace Armotheca.Combat
{
    /// <summary>Host-side: owns the current attack of the equipped weapon. Never branches on weapon category.</summary>
    [RequireComponent(typeof(TeamMember))]
    public class PlayerCombatController : MonoBehaviour
    {
        [SerializeField] private LayerMask _hitMask;

        [Inject] private IHostClock _clock;
        [Inject] private IOrbLauncher _orbs;        // the OrbSystem; the build has one per session, in SessionScope

        private readonly Collider[] _colliders = new Collider[16];
        private readonly HitCandidate[] _candidates = new HitCandidate[16];
        private TeamMember _team;
        private IAttack _attack;
        private int _baseDamage;
        private ulong _networkId;                   // set when the character spawns

        private void Awake() => _team = GetComponent<TeamMember>();

        /// <summary>Called when the equipped weapon changes: the profile of its category and its base damage.</summary>
        public void Equip(AbstractAttackProfile profile, int weaponBaseDamage)
        {
            _attack = profile != null ? profile.CreateAttack(_clock, _orbs) : null;
            _baseDamage = weaponBaseDamage;
        }

        /// <summary>Intent from the owner (RequestAttack). The aim direction is applied to the transform by the caller.</summary>
        public bool TryAttack() => _attack != null && _attack.TryStart(_clock.Tick);

        /// <summary>The player rolled.</summary>
        public void CancelAttack() => _attack?.Cancel(_clock.Tick);

        public void HostTick(uint tick)
        {
            if (_attack == null || !_attack.IsBusy(tick)) return;

            int count = 0;
            float radius = _attack.QueryRadius(tick);
            if (radius > 0f)
            {
                int found = Physics.OverlapSphereNonAlloc(transform.position, radius, _colliders, _hitMask);
                for (int i = 0; i < found; i++)
                {
                    if (!_colliders[i].TryGetComponent(out IDamageable target) || target.Team == _team.Team) continue;
                    _candidates[count++] = new HitCandidate(target, _colliders[i].transform.position,
                                                           _colliders[i].ClosestPoint(transform.position));
                }
            }

            _attack.Tick(new AttackFrame(tick, transform.position, transform.forward, _baseDamage, _networkId, _team.Team,
                                        new ArraySegment<HitCandidate>(_candidates, 0, count)));
        }
    }

    /// <summary>
    /// All orbs of one realm. Every peer runs it: flight is a function of spawn tick and direction, so it is the
    /// same everywhere. Only the host tests for hits; every peer moves the pooled visuals.
    /// </summary>
    public class OrbSystem : MonoBehaviour, IOrbLauncher
    {
        private struct Orb
        {
            public MagicOrbProfile Profile;
            public Vector3 Origin, Direction;
            public uint SpawnTick;
            public float Travelled;
            public int Damage;
            public ulong SourceId;
            public Team Team;
            public Transform Visual;
        }

        [SerializeField] private LayerMask _hitMask;
        [SerializeField] private int _maxActiveOrbs = 40;   // performance cap, see Technical Specifications

        [Inject] private IHostClock _clock;

        private readonly List<Orb> _orbs = new(40);
        private readonly Dictionary<MagicOrbProfile, Stack<Transform>> _visualPools = new();

        public event Action<Vector3> OnOrbEnded;           // impact or fizzle VFX / SFX

        /// <summary>Host: called by MagicOrbAttack. Clients: called from the replicated spawn event.</summary>
        public void Launch(MagicOrbProfile profile, Vector3 origin, Vector3 direction, int damage, ulong sourceId, Team team, uint tick)
        {
            if (_orbs.Count >= _maxActiveOrbs) return;
            _orbs.Add(new Orb
            {
                Profile = profile, Origin = origin, Direction = direction.normalized, SpawnTick = tick,
                Damage = damage, SourceId = sourceId, Team = team, Visual = RentVisual(profile, origin)
            });
        }

        /// <summary>Called on every peer; resolveHits is true on the host only.</summary>
        public void Tick(uint tick, bool resolveHits)
        {
            for (int i = _orbs.Count - 1; i >= 0; i--)
            {
                Orb orb = _orbs[i];
                float distance = Mathf.Min(_clock.ToSeconds(tick - orb.SpawnTick) * orb.Profile.Speed, orb.Profile.MaxRange);
                Vector3 from = orb.Origin + orb.Direction * orb.Travelled;
                bool ended = distance >= orb.Profile.MaxRange;

                if (resolveHits && Physics.SphereCast(from, orb.Profile.Radius, orb.Direction, out RaycastHit hit,
                                                      distance - orb.Travelled, _hitMask))
                {
                    if (hit.collider.TryGetComponent(out IDamageable target) && target.IsAlive)
                        target.ApplyDamage(new DamageInfo(orb.Damage, hit.point, orb.Direction, orb.SourceId, orb.Team, tick));
                    ended = true; // first damageable or wall ends the orb; the host replicates the end to clients
                }

                orb.Travelled = distance;
                orb.Visual.position = orb.Origin + orb.Direction * distance;

                if (ended) End(i, orb);
                else _orbs[i] = orb;
            }
        }

        private void End(int index, in Orb orb)
        {
            OnOrbEnded?.Invoke(orb.Visual.position);
            ReturnVisual(orb.Profile, orb.Visual);
            _orbs.RemoveAt(index);
        }

        private Transform RentVisual(MagicOrbProfile profile, Vector3 position)
        {
            if (!_visualPools.TryGetValue(profile, out var pool)) _visualPools[profile] = pool = new Stack<Transform>();
            Transform visual = pool.Count > 0 ? pool.Pop() : Instantiate(profile.OrbVisualPrefab, transform);
            visual.position = position;
            visual.gameObject.SetActive(true);
            return visual;
        }

        private void ReturnVisual(MagicOrbProfile profile, Transform visual)
        {
            visual.gameObject.SetActive(false);
            _visualPools[profile].Push(visual);
        }
    }
}
```

### Player Downed Flow (host)
1. `Health.OnDepleted` on a player → `PlayerMovementController.SetLock(LockReason.Downed, true)`, add a downed gate to `Health`, start the bleed-out timer ([Combat › Health and Downed](../../GDD/06_Balancing/Combat.md#health-and-downed)), enable a `ReviveInteractable` (an `IContinuousInteractable` with a `HoldProgress` set to the revive duration from the same table, see [Object Interaction](../Interaction/_Interaction_Module.md)).
2. Revive completed → `Health.Restore(reviveHealth)`, `RemoveLock(LockReason.Downed)`, remove the downed gate.
3. Timer expired or no other living player in the realm → eject to workshop (see [Magic Doors](../Exploration/Door_Instances.md)): drop backpack + hands at the downed position, keep the equipped weapon, `Health.Restore(1f)`.

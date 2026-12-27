---
id: _Combat_Module
type: module
module: Combat
namespace: Armotheca.Combat
status: Draft
---

# Combat Module

> **Design:** [_Combat_System](../../GDD/02_Systems/Combat/_Combat_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code)

> **Behind the design since 2026-12-26.** Attacks no longer come from input: in a realm every weapon in a weapon slot attacks by itself ([M_Auto_Attack](../../GDD/02_Systems/Combat/M_Auto_Attack.md)), and the payload's Element adds an effect to each hit ([M_Element_Effects](../../GDD/02_Systems/Combat/M_Element_Effects.md)). This doc still describes attacks started by the attack button, a sword chain and an aimed orb, and its orb budget assumes the old mob cap.

> **Behind the design since 2026-12-27.** A hit is now changed by the weapon's modifiers ([M_Attack_Modifiers](../../GDD/02_Systems/Combat/M_Attack_Modifiers.md), [M_Element_Effects](../../GDD/02_Systems/Combat/M_Element_Effects.md)) and by the door's forecast ([M_Horde_Forecast](../../GDD/02_Systems/Exploration/M_Horde_Forecast.md)), and a player has two weapon slots, not four. Armour, critical hits and a class of big enemies, which four modifiers need, do not exist in this doc.

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Sword_Swing](../../GDD/02_Systems/Combat/M_Sword_Swing.md) | [Attacks](#attacks) — `SwordSwingAttack`, `SwordSwingProfile` |
| [M_Magic_Orb](../../GDD/02_Systems/Combat/M_Magic_Orb.md) | [Attacks](#attacks) — `MagicOrbAttack`, `MagicOrbProfile`; [Orb System](#controller-and-orb-system) |
| [M_Health_And_Downed](../../GDD/02_Systems/Combat/M_Health_And_Downed.md) | [Player Downed Flow](#player-downed-flow-host); `Health` |
| [E_Sword](../../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md) | [Architecture](#architecture--implementation-approaches) — `IAttack` per category, created by its profile |
| [M_Attack_Modifiers](../../GDD/02_Systems/Combat/M_Attack_Modifiers.md) | Gap: not designed here |

---

## Technical Specifications

- **Attack profiles are not weapon stats:** Timing, reach and projectile parameters belong to a weapon category and do not vary between crafted weapons.
- **Performance budget:** ≤ 40 active orbs per realm and the mob cap of [Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure), with no GC allocations in combat loops (pooling, NonAlloc queries).

---

## Architecture & Implementation Approaches

### Selected: Approach C — Profiles as attack factories, damage gates and one orb system

**Key statements**
- Each `AbstractAttackProfile` creates its own attack, so a new attack type is a profile and an attack class, with no edits elsewhere.
- Every attack implements `IAttack` and runs on host ticks. `PlayerCombatController` holds the current one and never branches on weapon category.
- The component gathers hit candidates with non-allocating queries; the attack decides who is hit.
- `Health` owns hit points and the depleted transition only.
- Invulnerability is a list of `IDamageGate`s (roll, post-hit, downed); a hit lands only if every gate allows it.
- Team membership is its own small component; hostility is a comparison of teams.
- One `OrbSystem` per realm integrates all orbs from their spawn tick and direction. The host resolves hits; every peer moves pooled visuals. The one loop is the place to cap, profile and later batch orbs.
- Animations follow the profile timings; animation events are used only for VFX/SFX.

**Key decisions**
- Hit timing must be tick-based data.
- New weapon categories must not require edits to the controller.
- Roll, post-hit and downed invulnerability overlap, so a single callback is not enough.
- Orbs are events with deterministic local flight (see Networking), which needs one simulation shared by host and clients.
- The damage rule of [_Combat_System](../../GDD/02_Systems/Combat/_Combat_System.md) is unchanged: a hit deals the weapon's base damage.

### Rejected

- **Approach A — Profiles and attack executors:** the controller picks the executor by category, so every new attack edits it, and `Health` accepts only one outside source of invulnerability.
- **Approach B — Hit windows from animation events:** hits depend on animation assets, and a host that does not animate a character it is not showing would miss them.

---

## Networking

- **Host-authoritative damage:** Clients call a `[ServerRpc] RequestAttack(aimDirection)`; the host runs hit detection and applies damage. The attacking client plays the swing/cast animation immediately for responsiveness; the other clients see the attack through a cosmetic `[ObserversRpc]`.
- **The weapon in the hands attacks.** With empty hands, the host first draws one (`PlayerCarrier.DrawForAttack`: the slot drawn last, else the first filled one) ([M_Carry_Model](../../GDD/02_Systems/Interaction/M_Carry_Model.md)).
- **Orbs:** Replicated as an `[ObserversRpc]` spawn event (origin, direction, tick) with deterministic flight on every client; only the host resolves hits. Preferred over spawning a networked object per orb for bandwidth.
- **Health:** `SyncVar<int>` on the mob/player `NetworkBehaviour`, with `onChanged` callbacks for UI and hit flashes. The downed state is a `SyncVar` too.
- **Lag compensation** is not used: [_Networking_Module › Setup](../Networking/_Networking_Module.md#setup).
- **Invulnerability** is decided on the host by `PlayerVitals`: it opens the roll window from the replicated roll start and the post-hit window from the hit's tick.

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

**Status**
- `RollGate` is superseded: it asks the movement controller, while `PlayerVitals` now opens the roll window on the host (see Networking).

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
        public readonly int BaseDamage;          // from the weapon in the hands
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
    /// <summary>Host-side: owns the current attack of the weapon in the hands. Never branches on weapon category.</summary>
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

        /// <summary>Called when the weapon in the hands changes: the profile of its category and its base damage.</summary>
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

Rules: [M_Health_And_Downed](../../GDD/02_Systems/Combat/M_Health_And_Downed.md). Values: [Combat › Health and Downed](../../GDD/06_Balancing/Combat.md#health-and-downed).

1. `Health.OnDepleted` on a player → `PlayerMovementController.SetLock(LockReason.Downed, true)`, add a downed gate to `Health`, start the bleed-out timer, enable a `ReviveInteractable` (an `IContinuousInteractable` whose `HoldProgress` lasts the revive duration).
2. Revive completed → `Health.Restore(reviveHealth)`, `SetLock(LockReason.Downed, false)`, remove the downed gate.
3. Nobody inside the realm can stand → cut the bleed-out timer short.
4. Timer expired → eject to the workshop ([Door_Instances](../Exploration/Door_Instances.md)): put a drawn weapon back into its slot, drop backpack + hands at the downed position, keep the weapon slots, `Health.Restore(1f)`.

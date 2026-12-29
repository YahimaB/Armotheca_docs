---
id: _Combat_Module
type: module
module: Combat
namespace: Armotheca.Combat
status: Draft
---

# Combat Module

> **Design:** [_Combat_System](../../GDD/02_Systems/Combat/_Combat_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Targets](#targets) · [Automatic Attacks](#automatic-attacks) · [Modifier Pipeline](#modifier-pipeline) · [Hit Resolution](#hit-resolution) · [Statuses](#statuses) · [Orb System](#orb-system) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Auto_Attack](../../GDD/02_Systems/Combat/M_Auto_Attack.md) | [Automatic Attacks](#automatic-attacks) — `PlayerCombat`, `SlotAttack` |
| [M_Sword_Swing](../../GDD/02_Systems/Combat/M_Sword_Swing.md) | [Automatic Attacks](#automatic-attacks) — `SwordSwingAttack` |
| [M_Magic_Orb](../../GDD/02_Systems/Combat/M_Magic_Orb.md) | [Automatic Attacks](#automatic-attacks) — `MagicOrbAttack`; [Orb System](#orb-system) |
| [M_Attack_Modifiers](../../GDD/02_Systems/Combat/M_Attack_Modifiers.md) | [Modifier Pipeline](#modifier-pipeline), [Hit Resolution](#hit-resolution) (Actions) |
| [M_Element_Effects](../../GDD/02_Systems/Combat/M_Element_Effects.md) | [Statuses](#statuses) |
| [M_Hit_Rules](../../GDD/02_Systems/Combat/M_Hit_Rules.md) | [Hit Resolution](#hit-resolution) |
| [M_Health_And_Downed](../../GDD/02_Systems/Combat/M_Health_And_Downed.md) | [Player Downed Flow](#player-downed-flow-host); `Health` |
| [E_Sword](../../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md) | One attack profile each ([Data](#data)) |

---

## Technical Specifications

- **Attack profiles are not weapon stats:** interval, reach and projectile values belong to a weapon type and do not vary between crafted weapons. What varies is the Base Damage and the modifiers.
- **Everything runs on the host tick.** Clients see attacks, orbs and hits as events and never compute a hit.
- **Combat is flat:** ranges, arcs and orbs are tested in the ground plane against circles. Only walls are tested with physics.
- **Performance, one realm at its caps** (150 horde mobs, four players, two weapons each): 1 ms per tick for attacks, hits, orbs and statuses together, no allocation in steady state. At most 160 orbs in a session.

---

## Architecture & Implementation Approaches

### Selected: Approach D — Attacks compiled from modifiers, one hit resolver, targets without physics

**Key statements**
- **Kept from the build:** `Health` with its gates, `PlayerVitals`, `PlayerRevive`, profiles that create their attack, `OrbSystem` with event-replicated orbs.
- **Replaced:** `PlayerCombat` (no input, two weapons at once), both attacks, the hit test of orbs. `AimAssist` and the sword chain go.
- **New:** `TargetField`, `AttackCompiler`, `HitResolver`, `StatusBoard`.
- An enemy is an `ITarget`: a small interface over a position, a radius and a few traits. A horde mob is a plain object of the horde, a beast a networked object; combat cannot tell them apart.
- **A weapon is compiled once** when it comes into a slot: profile, Base Damage and modifiers become one `AttackSpec`, a value with final numbers. Nothing asks for a modifier during a fight, except the resolver for the Action.
- **Each modifier group has one place:** Basic changes numbers of the spec, Shape its form, Element is one status the resolver leaves, Action one of six small classes that react to a hit.
- `HitResolver` is the only code that takes health from an enemy.
- `TargetField` belongs to a realm. A player attacks only while they have one, which is what makes the workshop safe.

**Key decisions**
- 6 × 7 × 7 × 7 combinations per weapon type must work without anybody having thought of them. That is only true if the groups never look at each other.
- 150 enemies are too many for a collider and a component each ([Horde](../Exploration/Horde.md)).
- Damage, statuses and Actions have to follow the same steps for swings, orbs, jumps and echoes.
- Hit timing must be tick-based data.

### Rejected

- **Approach A — A class per modifier with hooks** (`OnAttack`, `OnHit`, `OnKill`): 24 classes, an order of hooks that matters, and virtual calls per hit; eighteen of the 24 are only numbers.
- **Approach B — Hit windows from animation events:** hits depend on animation assets, and a host that does not animate a character it is not showing would miss them.
- **Approach C — The build's profiles with a physics query per attack:** a collider per horde mob, a `GetComponentInParent` per candidate, and a buffer of 24 for a crowd of 150.

---

## Networking

- **No attack intent.** The host knows the weapons in the slots, the position of every player and all targets, and attacks by itself.
- **What clients get:**

  | Event | Content | Channel |
  | --- | --- | --- |
  | Attack shown | Player, slot, direction; for a sword the arc comes from the spec, which every peer compiles from the replicated weapon | Unreliable RPC of `PlayerCombat` |
  | Orb started, orb ended | [Orb System](#orb-system) | Reliable RPC |
  | Hits on horde mobs | Batched per tick by the horde | [Horde › Networking](../Exploration/Horde.md#networking) |
  | Hits on beasts, guardians, dummies | `Health` (`SyncVar`), status mask (`SyncVar<ushort>`) of their `CreatureTarget` | On change |
  | Next attack of each slot | Tick, for the fill on the HUD, `SyncVar<uint>` × 2 | On change; only sent to the owner |

- **Direction of the swing** is the direction to the nearest enemy, not the player's facing; the character's body does not turn for it.
- **Lag:** the host tests against the position it has of a player. At 150 ms the arc trails by about half a metre, which the generous reach hides; no compensation is planned.
- **Health** of players: `SyncVar<int>` with the downed state beside it. Invulnerability is decided on the host by `PlayerVitals`: roll window from the replicated roll start, post-hit and arrival windows from ticks.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `SwordSwingProfile` | interval, wind-up, arc, reach, push, stagger | [Combat › Sword Swing](../../GDD/06_Balancing/Combat.md#sword-swing) |
| `MagicOrbProfile` (`AttackProfile_Wand`, `AttackProfile_Staff`, one per mob shot) | interval, speed, radius, range, passes through | [Combat › Magic Orb](../../GDD/06_Balancing/Combat.md#magic-orb), [Mob Attacks](../../GDD/06_Balancing/Combat.md#mob-attacks) |
| `AttackModifierDefinition` (24 assets) | stat changes, form, status or Action with its values | [Combat › Weapon Modifiers](../../GDD/06_Balancing/Combat.md#weapon-modifiers) |
| `CombatSettings` | critical factor, floor of a hit, lowest armour | [Combat › Hit Rules](../../GDD/06_Balancing/Combat.md#hit-rules) |
| `CombatSettings` | player health, windows, bleed-out, revive; stock and quality of the starter sword | [Combat › Health and Downed](../../GDD/06_Balancing/Combat.md#health-and-downed), [_Combat_System](../../GDD/02_Systems/Combat/_Combat_System.md#interactions) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `PlayerCombat.OnAttackShown` (every peer) | A slot attacks | Swing and cast views, slot flash on the HUD, audio |
| `HitResolver.OnHit` (host) | A hit landed: target, amount, critical, eaten by armour, element, by whom | Horde batch, dummies |
| `HitResolver.OnKilled` (host) | A hit or a burn killed | Drops, Hunger |
| `Health.OnDamaged`, `OnDepleted` | As before | Downed flow (players), death (beasts, guardians) |
| `OrbSystem.OnOrbStarted`, `OnOrbEnded` (every peer) | — | VFX, audio |

---

## Targets

```csharp
namespace Armotheca.Combat
{
    /// <summary>An enemy as combat sees it. Host only. Implemented by a horde mob (plain object) and by CreatureTarget (component).</summary>
    public interface ITarget
    {
        Vector3 Position { get; }
        float Radius { get; }
        bool IsAlive { get; }
        TargetTraits Traits { get; }          // Big, Guardian
        int Armour { get; }                   // from data; Sunder is on the board
        StatusBoard Statuses { get; }

        /// <summary>Takes the final amount. Returns true if that killed it.</summary>
        bool TakeDamage(int amount, HitMarks marks);

        /// <summary>Moves it and stops it until that tick. Never called for a big one.</summary>
        void Push(Vector3 offset, uint staggerEndsAt);
    }

    [Flags]
    public enum TargetTraits : byte { None = 0, Big = 1, Guardian = 2 }

    /// <summary>What enemies go for and hit: a player (PlayerVitals) or a planted rig (Exploration).</summary>
    public interface IPrey
    {
        Vector3 Position { get; }
        float Radius { get; }
        bool IsStanding { get; }

        /// <summary>isAttack: a shot or a strike, which interrupts a hold; a touch does not.</summary>
        void TakeHit(int damage, bool isAttack, uint tick);
    }
}
```

- **`TargetField`** holds the targets of one realm in cells of 2 m. It sorts them anew on the first query of a tick or after one came or went, into flat arrays, so nobody has to report a movement. Queries fill a buffer owned by the caller: `FindNearest(place, range, except)`, `InArc`, `InCircle`, `AlongPath` (whatever a circle touches between two places, nearest first: a moving orb and the strip of a Pierce alike). All add the target's radius. It also keeps the list of `IPrey` of the realm, which the horde and the orbs of mobs read. `Flat` (Core) holds the arithmetic in the ground plane.
- It is registered in `RealmScope`. The horde adds and moves its mobs; `CreatureTarget`, a component on beasts, guardians and dummies, adds itself and wraps their `Health`.
- **Who is where:** `Expedition` calls `PlayerCombat.EnterField` with the realm's `HitResolver`, which knows the field, when a player has arrived, and `LeaveField()` when they go home. Without a field there are no attacks. A character that despawns inside a realm only forgets the field: its replicated charge stays as it is, because when a session ends the host has already lost the authority to change it.

---

## Automatic Attacks

`PlayerCombat` owns two `SlotAttack`s, one for each slot of the `WeaponSlots` of `PlayerInventory` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)), and runs them on the host tick. It reads no other slot group: a weapon in the backpack does not attack.

1. **Compile:** on `SlotGroup.OnSlotChanged` of the weapon slots and on entering a field, each slot whose weapon is another one gets a new `AttackSpec` and a new attack, and waits one interval before the first attack.
2. **Ready:** when the tick has come, the attack looks for the nearest target within reach (sword) or range (wand, staff). Without one it stays ready and asks again every third tick.
3. **Attack:** the attack runs; the next one is due an interval after its start.
4. **Not while downed.** Nothing else holds a weapon back.

| Attack | How it works |
| --- | --- |
| `SwordSwingAttack` | After the wind-up it hits once everything in its arc. *Forked* makes two arcs, turned to both sides; a target in both is hit twice. *Ring* makes the arc 360°. *Seeking* plans a second, smaller arc towards the nearest target not hit yet, 0.15 s later |
| `MagicOrbAttack` | Launches one orb, or two with *Forked*, with the flight of the spec. It passes over enemies behind a wall: of the four nearest it takes the first with a free line (`IOrbLauncher.IsFree`) |

**Pushes:** a sword pushes away from the player, an orb along its flight. Big targets are skipped by the resolver.

---

## Modifier Pipeline

`AttackCompiler.Compile(weapon, settings, forecast)` is pure and returns an `AttackSpec`:

1. **Profile:** the plain attack of the weapon type sets the numbers of the spec, one per `AttackStat`.
2. **Basic and Shape:** each is a list of `StatChange`s for a sword and one for an orb, a factor and a term for one named number, applied in the order Basic, Shape.
3. **Element:** the spec gets the status with its strength times the forecast's factor for that Element.
4. **Action:** the spec gets the Action's numbers and its strength times the forecast's factor.

| Group | Data it uses | Code it needs |
| --- | --- | --- |
| Basic (6) | Stat changes: damage, interval, critical chance, armour ignored, the two size factors | None of its own |
| Shape (6) | Stat changes: reach, arc, speed and radius, and the numbers that switch a behaviour on (below) | One branch per behaviour, in the attack or the orb system |
| Element (6) | `StatusKind`, strength, seconds | One rule per status, in `StatusRules` |
| Action (6) | `ActionKind`, strength, reach, count | One `IHitAction` class each, stateless |

- **A form is a number that is not zero,** so nothing in a fight knows a modifier by name:

  | Number | Behaviour | Set by |
  | --- | --- | --- |
  | `Spread`, `BlowShare` | Two arcs or two orbs, each with a share of the damage | Forked |
  | `FollowUpArc`, `FollowUpShare`, `FollowUpDelay` | A sword strikes once more at whoever is left | Seeking |
  | `HomingSight`, `TurnPerSecond` | The orb homes in | Seeking |
  | `CircleRadius`, `CircleSeconds`, `TurnPerSecond`, `HitsAgainSeconds` | The orb circles its wielder | Ring |

- **A seventh modifier in a group** is a row in the table (`AttackTable` in `Scripts/Editor/Greybox`), and at most one new number with one branch, one status rule or one Action class.
- The spec is compiled on every peer from the replicated weapon, so views know arc, reach and orb size without being told.

---

## Hit Resolution

`HitResolver.Resolve(in Hit)`, one per realm, follows the steps of [M_Hit_Rules](../../GDD/02_Systems/Combat/M_Hit_Rules.md#rules) in that order. Its arithmetic is the pure `HitRules.Damage`.

- **A `Hit`** is spec, target, direction, wielder, share (1 for a first hit) and whether it is critical.
- **Critical** is rolled once per attack and target for the first hit (`Strike`) and passed on to what follows from it (`PassOn`).
- **After the damage:** the status is left on the target if it lives, the push follows, then the Action runs. Only `Strike` starts an Action, so a second hit never does. Impact sets the sword's own push to nothing.
- **Actions** get the hit and the resolver, look for further targets and call `PassOn`:

  | `IHitAction` | Does |
  | --- | --- |
  | `PierceAction` | Sword only: everything in a lane behind the target. For orbs Pierce is part of the flight: the wand's orb gets three more enemies, the staff's a second pass, and the orb system gives those hits the share |
  | `ImpactAction` | Pushes the target itself |
  | `BurstAction` | Everything in a circle except the target |
  | `ChainAction` | Nearest target not hit yet, from the last one, up to its count |
  | `EchoAction` | `PassOnLater`: the hit waits in the resolver's list for a later tick |
  | `HungerAction` | Follows a kill instead of a hit, also one by a second hit or by a burn of this weapon: heals the wielder within a limit per second |

- **`ActionStrength(spec, target)`** is the only place that says how strong an Action is, for swords and orbs alike. That is where the forecast acts, and where a target with the trait `Guardian` is spared it.
- **Late hits** (Echo, and what a crowded tick had no room for) are dropped if their target has died meanwhile. Seeking's second strike belongs to the sword's attack.
- **Hits per tick** can grow large (Forked + Burst in a crowd of 100). The resolver handles at most 400 per tick and realm and moves the rest to the next one; nobody sees 33 ms.
- **`HitDisplay`**, one networked object per realm, sends what Actions did, at most 30 sights per tick in one unreliable message: a streak for Pierce, a ring for Burst, a jagged leap for Chain, a small ring for Echo, a thin line to the wielder for Hunger. The resolver itself is driven on the host tick by the realm's `MobDirector`; the two must not know each other both ways, or the container refuses the second realm of a session.

---

## Statuses

`StatusBoard` is an object inside every target, made once with it: six end ticks with their strengths, the tick until which Shock cannot return, and whose fire burns. `StatusRules` holds what each status does and is pure.

| Status | Read by |
| --- | --- |
| Burn | The resolver: a bite every half second from the moment it was lit, strength × the weapon's damage (`AttackSpec.Damage`) per second, past armour, credited to the weapon that lit it |
| Hex, Sunder | `HitRules.Damage` |
| Shock | Movement and attacks of the target: stands still while it lasts |
| Quell | The target's own damage, when it touches, strikes or shoots |
| Chill | The target's speed |

- **A new status of the same kind renews it.** The stronger of the two strengths stays while both would run; a Burn keeps the higher damage.
- **Guardians:** `StatusRules.Apply` ignores Chill and Shock and halves Quell.
- **Views** get a mask of six bits per target and draw one mark per bit in the Element's colour (`StatusMarks`).

---

## Orb System

One per session, in the workshop scene, as in the build; each orb now belongs to a `TargetField`, or to none when it comes from a mob.

- **An orb is an event** that every peer flies by itself from its start (`OrbLaunch`): ID, speed, radius, colour, and a **leg**: place, direction, start tick, length, and whether it ends at a wall.

  | Flight | How | Ends |
  | --- | --- | --- |
  | Straight | One leg | Range, wall, or its last allowed enemy |
  | Back again (staff with Pierce) | A second leg the same way back | At the origin, wall |
  | Circling (Ring) | On a circle around the wielder's current position, start angle from the direction | After its seconds. Walls are ignored |
  | Homing (Seeking) | The host turns it towards the nearest target ahead, ten times a second at most, and sends each turn as a new leg | Range as flown distance, wall, last enemy |

- **Forms combine:** a weapon has one Shape, so an orb circles or homes in, never both. Pierce on a circling orb adds enemies (wand) or sends it round once more the other way (staff).
- **Hits** are swept circles against the `TargetField` between two ticks. Walls stand still, so one `SphereCast` at the launch tells how far a straight orb gets; its range is cut there and it ends with a flash on every peer without a message.
- **Each enemy once per pass:** an orb remembers whom it has hit in a small fixed array and forgets it when it turns round; an orbiting staff orb may hit the same enemy again after half a second.
- **Clients** are told an orb's end only if it comes before its natural one. A client that missed it cleans up after four seconds.
- **Orbs of mobs** test the `IPrey` of their realm, players and rigs alike, as circles, and hit through `TakeHit`.

---

## Unity C# Reference Code

### Specs and Rules

As built; the classes are in `Scripts/Combat/Domain`.

```csharp
namespace Armotheca.Combat
{
    /// <summary>The numbers of an attack: the profile of a weapon type sets them, modifiers change them. 0 switches a behaviour off.</summary>
    public enum AttackStat : byte
    {
        Damage, Interval, Reach, CriticalChance, IgnoresArmour, BigFactor, SmallFactor,
        Spread, BlowShare,                                                              // two blows side by side
        Windup, Arc, Push, StaggerSeconds, FollowUpArc, FollowUpShare, FollowUpDelay,   // a sword
        OrbSpeed, OrbRadius, PassesThrough, HitsAgainSeconds, TurnPerSecond, HomingSight,
        CircleRadius, CircleSeconds, MoreEnemies, SecondPass,                           // an orb
    }

    /// <summary>One attack in final numbers: made once for a weapon or a mob's shot, then only read.</summary>
    public sealed class AttackSpec
    {
        public WeaponType Type;
        public Team Side;               // whom an orb hurts
        public StatusValues Status;     // Kind, Strength, Seconds, ImmuneSeconds
        public ActionValues Action;     // Kind, Strength, Reach, Width, Count, Seconds
        public Color Color;
        public float this[AttackStat stat] { get; set; }
    }

    /// <summary>M_Hit_Rules in one function. Pure.</summary>
    public static class HitRules
    {
        public static int Damage(in Hit hit, uint tick, CombatSettings settings, out HitMarks marks)
        {
            var spec = hit.Spec;
            var target = hit.Target;
            var damage = spec.Damage * hit.Share;
            damage *= (target.Traits & TargetTraits.Big) != 0 ? spec[AttackStat.BigFactor] : spec[AttackStat.SmallFactor];
            damage *= hit.IsCritical ? settings.CriticalFactor : 1f;
            damage *= 1f + target.Statuses.StrengthOf(StatusKind.Hex, tick);

            var left = Mathf.Max(settings.LowestArmour, target.Armour - target.Statuses.StrengthOf(StatusKind.Sunder, tick));
            var dealt = spec.Is(AttackStat.IgnoresArmour) && left > 0f ? damage : damage - left;
            dealt = Mathf.Max(dealt, damage * settings.LeastShare, 1f);
            marks = /* critical, dulled by armour */;
            return Mathf.RoundToInt(dealt);
        }
    }
}
```

### Health and Gates

**In the build:** `TeamMember`, `IDamageable` and the direction, source and team of `DamageInfo` are gone. `ITarget` and `IPrey` decide who can hurt whom; `DamageInfo` holds amount, tick and `IsAttack`.

Players, Elemental Beasts, Apex Guardians and dummies have a `Health`; horde mobs do not ([Horde](../Exploration/Horde.md)).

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

    /// <summary>Short invulnerability: after a hit, during a roll, on arrival. In the build one class, WindowGate, opened by PlayerVitals.</summary>
    public sealed class PostHitGate : IDamageGate
    {
        private readonly uint _windowTicks;
        private uint _lastHitTick;
        private bool _wasHit;

        public PostHitGate(uint windowTicks) => _windowTicks = windowTicks;

        public void RecordHit(DamageInfo info) { _lastHitTick = info.Tick; _wasHit = true; }
        public bool Blocks(in DamageInfo info) => _wasHit && info.Tick - _lastHitTick < _windowTicks;
    }

}
```

### Slots

```csharp
namespace Armotheca.Combat
{
    /// <summary>An attack of one weapon type, compiled for one weapon. Plain C#, driven by host ticks.</summary>
    public interface IAttack
    {
        /// <summary>Starts at the nearest target. False: nobody is within reach.</summary>
        bool TryStart(in AttackContext context);

        /// <summary>Wind-up and second strikes. False when nothing is pending.</summary>
        bool Advance(in AttackContext context);
    }

    /// <summary>The player behind an attack, as hits and orbs see them. Implemented by PlayerCombat.</summary>
    public interface IWielder
    {
        ulong PlayerId { get; }
        Vector3 Position { get; }
        void Heal(int amount);            // Hunger; the limit per second is kept by the resolver
    }

    /// <summary>What an attack may use during one tick.</summary>
    public readonly struct AttackContext
    {
        public readonly uint Tick;
        public readonly Vector3 Origin;
        public readonly TargetField Field;
        public readonly HitResolver Hits;
        public readonly IOrbLauncher Orbs;
        public readonly IWielder Wielder;     // who is healed by Hunger, whom a Ring orb circles

        public AttackContext(uint tick, Vector3 origin, TargetField field, HitResolver hits, IOrbLauncher orbs, IWielder wielder)
        {
            Tick = tick;
            Origin = origin;
            Field = field;
            Hits = hits;
            Orbs = orbs;
            Wielder = wielder;
        }
    }

    /// <summary>One weapon slot on the host: the compiled weapon and when it attacks next.</summary>
    public sealed class SlotAttack
    {
        private const uint RetryTicks = 3;

        private readonly IHostClock _clock;
        private ItemValue _weapon;
        private AttackSpec _spec;
        private IAttack _attack;

        public SlotAttack(IHostClock clock) => _clock = clock;

        public uint NextAt { get; private set; }

        /// <summary>Call whenever the slot or the field changes. The same weapon goes on where it was.</summary>
        public void Set(in ItemValue weapon, AbstractAttackProfile profile, in AttackSpec spec)
        {
            if (_attack != null && _weapon.Equals(weapon)) return;
            _weapon = weapon;
            _spec = spec;
            _attack = profile != null ? profile.CreateAttack(spec, _clock) : null;
            NextAt = _clock.Tick + _clock.ToTicks(spec.Interval);
        }

        public void Clear() { _weapon = ItemValue.None; _attack = null; }

        /// <summary>Returns true in the tick an attack starts.</summary>
        public bool Tick(in AttackContext context)
        {
            if (_attack == null) return false;
            _attack.Advance(context);
            if (context.Tick < NextAt) return false;
            if (!_attack.TryStart(context))
            {
                NextAt = context.Tick + RetryTicks;
                return false;
            }
            NextAt = context.Tick + _clock.ToTicks(_spec.Interval);
            return true;
        }
    }
}
```

### Player Downed Flow (host)

Rules: [M_Health_And_Downed](../../GDD/02_Systems/Combat/M_Health_And_Downed.md). Values: [Combat › Health and Downed](../../GDD/06_Balancing/Combat.md#health-and-downed).

1. `Health.OnDepleted` on a player → `PlayerMovementController.SetLock(LockReason.Downed, true)`, add a downed gate to `Health`, start the bleed-out timer, enable a `ReviveInteractable` (an `IContinuousInteractable` whose `HoldProgress` lasts the revive duration).
2. Revive completed → `Health.Restore(reviveHealth)`, `SetLock(LockReason.Downed, false)`, remove the downed gate.
3. Nobody inside the realm can stand → cut the bleed-out timer short.
4. Timer expired → `PlayerInventory.DropAll(withWeapons: false)` at the downed position: the backpack goes into the `SceneInventory` of the realm and the weapon slots stay filled. Then eject to the workshop ([Door_Instances](../Exploration/Door_Instances.md)) and `Health.Restore(1f)`.

---

## Testing Notes

- EditMode, `AttackCompiler`: each of the 24 modifiers alone against the table of the balancing sheet, for all three weapon types; a hardened and a weak treatment; a weapon with four modifiers equals its parts applied one after another.
- EditMode, `HitRules`: the six steps in order; an Iron sword against a Barkback with and without Keen; Sunder below zero; the floor.
- EditMode, resolver with fake targets: Burst does not hit its target twice; Chain never returns; Echo starts no second Echo; Burst with Burn leaves the burn on all; Hunger stops at its limit; a kill by a burn counts for it.
- EditMode, flights: `Straight`, `Return` and `Orbit` give the same position for the same tick on every peer.
- PlayMode: no attack in the workshop; one within an interval after arriving; none while downed; a weapon swapped in the realm waits one interval; a weapon in the backpack never attacks; bleeding out empties the backpack and keeps the weapon slots.
- Arena ([Test_Labs](../Automation/Test_Labs.md#the-combat-arena)): every modifier is told apart from the plain weapon by somebody who does not know which one it is.

## Open Technical Questions

- Whether 160 orbs with trails stay within the draw budget on a Steam Deck.
- Whether the swing direction should follow the character's facing after all ([M_Sword_Swing](../../GDD/02_Systems/Combat/M_Sword_Swing.md#open-questions)); the attack takes a direction, so it is one line.

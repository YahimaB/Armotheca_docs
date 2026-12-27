---
id: Horde
type: topic
module: Exploration
status: Draft
---

# Horde

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md) · [M_Realm_Pressure](../../GDD/02_Systems/Exploration/M_Realm_Pressure.md) · [M_Horde_Forecast](../../GDD/02_Systems/Exploration/M_Horde_Forecast.md) · [_Mob_Roster](../../GDD/03_Entities/Mobs/_Mob_Roster.md)

**Contents:** [Problem](#problem) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [The Grid and the Flow Field](#the-grid-and-the-flow-field) · [Behaviours](#behaviours) · [Waves](#waves) · [What a Mob Does to Others](#what-a-mob-does-to-others) · [Forecast](#forecast) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Problem

Up to the hard cap of [Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure) enemies per realm, in up to four realms, simulated by one host that also renders, and seen by up to four players. The build's mob is a networked object with a `NavMeshAgent`, a `NetworkTransform` and five components, capped at 20. This topic covers all Minor Fauna. Elemental Beasts and Apex Guardians stay what they are ([Mob_AI](Mob_AI.md)).

## Technical Specifications

- **Cap:** 150 horde mobs per realm; beasts count towards it.
- **Host budget:** 1 ms per tick for one realm at the cap, steering, touch and replication together, without allocation.
- **Traffic:** at most 80 kbit/s to each client in a realm at the cap ([below](#networking)); nothing to anybody else.
- **Delay on clients:** a mob is drawn about a quarter of a second behind the host. Touch damage and hits are decided by the host's position.

## Architecture & Implementation Approaches

### Selected: Approach B — Mobs as data in one system per realm, a shared flow field and batched snapshots

**Key statements**
- `HordeSystem`, one networked scene object per realm, owns an array of 150 `HordeMob`s, plain objects made once. A mob has an index from 0 to 149 and no `GameObject` on the host unless the host player is there to see it.
- **One flow field for all.** From every standing player and every rig a wave spreads over the realm's grid; each cell learns the direction to the nearest of them. All mobs read it. A path costs the same for one mob and for 150.
- `HordeMob` implements `ITarget`, so weapons treat it like any enemy ([_Combat_Module › Targets](../Combat/_Combat_Module.md#targets)).
- **Behaviours are strategies** without state: `Swarm`, `Chaser` and `Brute` walk and touch, `Spitter` keeps a distance and shoots. Their state is in the mob.
- Positions go out in one unreliable packet for the whole horde, everything that must not be lost in one reliable batch per tick.
- `HordeView` on each client draws the mobs with pooled local bodies.

**Key decisions**
- A networked object costs a spawn message, a transform stream and an agent each. 150 of them are neither affordable for the host nor for the wire.
- In an open realm with a few rocks and walls, everything walks to the nearest player; there is nothing individual to plan.
- Replacing the inside later with jobs and Burst stays possible: positions, speeds and states are already flat data of one class ([Performance_Architecture §6](../Architectures/Performance_Architecture.md#6-jobs-and-burst)).

### Rejected

- **Approach A — The build's `MobBrain` with a higher cap:** measured at 1.7 ms with 20 mobs and a guardian; agents, transforms and animators grow with every mob.
- **Approach C — Every client simulates the horde from the same inputs:** the inputs are the positions of players, which every peer knows at another time; the hordes drift apart, and corrections cost what snapshots cost.
- **Approach D — ECS:** excluded by the stack ([Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided)), and this one system does not need it.

## Networking

| What | Form | Rate | Size at the cap |
| --- | --- | --- | --- |
| Snapshot | Unreliable RPC with one byte array: tick, then for each living mob index (1 byte), x and z (12 bits each over 128 m, so 3 cm), status mask (1 byte) | 5 per second | 750 bytes: 30 kbit/s |
| Hits | Unreliable RPC: for each mob hit since the last one index, summed damage (2 bytes), flags for critical and clang; a big mob's health share | 10 per second, only with hits | 600 bytes: at most 48 kbit/s |
| Lives | Reliable RPC per tick with changes: spawned (index, mob, position), died, moved by a jump, swelling, dormant or awake | On change | A wave of 30: 200 bytes |
| Pressure level, chaos modifier | `SyncVar`s of `MobDirector`, as in the build | On change | — |

- **Entering a realm late:** `OnObserverAdded` is called on the host when a player starts to observe the horde; it sends that player one reliable full state: every living mob with its type and position. This is the one place where state goes by RPC instead of a `SyncList`, because a `SyncList` of 150 changing structs would send reliably what is only worth sending once.
- **Clients interpolate** between the last two snapshots with 250 ms delay. A mob that is missing in a snapshot but was not reported dead keeps walking for a moment and is right again with the next one. The facing follows the movement.
- **An index is used again** only two seconds after its mob has died, so a late snapshot never moves a newborn.
- **The host's own view** reads the array directly.

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MobDefinition` (one per skin) | health, armour, damage, speed, `IsBig`, behaviour, drops, colour and body | [Combat › Mobs](../../GDD/06_Balancing/Combat.md#mobs), [Mob Drops](../../GDD/06_Balancing/Combat.md#mob-drops) |
| `AttackPattern_Spit`, `AttackProfile_<Skin>Shot` | distance, warning, recovery; speed of the shot | [Combat › Mob Attacks](../../GDD/06_Balancing/Combat.md#mob-attacks) |
| `MobSpawnTable` (one per realm) | wave entries: mob, weight, from which level, most per wave | [Exploration › Waves](../../GDD/06_Balancing/Exploration.md#waves) |
| `MobSpawnTable` | ring, distance left behind, beast zones, ambusher chance | [Exploration › Mobs](../../GDD/06_Balancing/Exploration.md#mobs) |
| `PressureSettings` (one asset for all realms) | level time, wave interval and size, alive caps, beasts per wave | [Exploration › Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure) |
| `ForecastSettings` | factors, expeditions per forecast | [Exploration › Horde Forecast](../../GDD/06_Balancing/Exploration.md#horde-forecast) |
| `RealmGrid` (one per realm, generated) | walkable cells and their band | Baked from the realm's NavMesh by the greybox generator |

IDs of the skins: `BrambleStalker`, `VoidSlime`, `ThornMite`, `CinderMite`, `RimeMite`, `Barkback`, `Slagback`, `Geodeback`, `Rimeback`, `Thornspitter`, `Ashspitter`, `Shardspitter`, `Hailspitter`; the ambusher is `BrambleAmbusher`, a Bramble Stalker that starts dormant.

## The Grid and the Flow Field

- **`RealmGrid`:** cells of 1 m over the realm, each blocked or walkable, with its band. The generator samples the baked NavMesh with a radius of 0.5 m. A realm of 70 × 116 m has 8,120 cells.
- **`FlowField`** is a breadth-first spread from the cells of all sources over eight neighbours, with corners cut only where both sides are free. It keeps a distance and a direction per cell. It is rebuilt four times a second, or at once when a source appears or goes, into the second of two buffers. Cost: about 0.15 ms per rebuild.
- **Sources** are `IHordePrey`: players who can fight, and planted rigs. A downed player is no source, so the horde turns to whoever still stands; with no source left it stands around.
- **The last three metres** a mob walks straight at its prey, if no blocked cell lies between.
- **Brutes** use the same field; their radius is under a cell.

## Behaviours

Each tick every mob moves; its wish (direction and state) is renewed ten times a second, a third of the horde per tick.

- **Velocity** = wish × speed × (1 − Chill) × realm challenge + separation. Separation pushes a mob out of the circles of its neighbours, found through the cells of the `TargetField`; a brute pushes and is not pushed. The result is clipped to walkable cells, sliding along blocked ones.
- **States:** `Dormant`, `Walking`, `Staggered` (a push: moved over 0.1 s, then still), `Swelling`, `Recovering`. Shock stops a mob in any of them.

| Behaviour | Wish |
| --- | --- |
| `Swarm` | The field's direction, turned a little to the side by its index and time, so mites arrive from several sides |
| `Chaser` | The field's direction |
| `Brute` | The field's direction; never `Staggered` |
| `Spitter` | Towards the prey beyond its far distance, away from it inside its near one, else still. Still, with a free line and its recovery over: `Swelling`, then one mob orb at where the prey stood when the swelling began. A stagger or a shock ends the swelling without a shot |

- **Left behind:** a mob farther than the limit from every source is moved into the ring around the nearest one; clients get a jump instead of a slide.
- **Entry and Apex Arena:** nothing spawns there, everything may walk there.

## Waves

- `WaveDirector` (plain, host) replaces the wandering spawns of `MobPopulation`; beast zones and ambushers stay there. It holds the `PressureModel`, which gains wave size and keeps interval and alive cap.
- Every interval it makes one wave **per player** in Outer or Deep Grounds: size by level, each place filled by weight among the entries of the level, spitters and shellbacks up to their limit, beasts from their level on through `MobDirector.Spawn`. What does not fit under the alive cap is left out.
- **Places:** random points in the ring that are walkable, in the right band and connected (they have a distance in the field). Eight tries per mob, then the wave is one smaller.
- **Spread:** at most 15 mobs are spawned per tick.
- **Letter guarantee:** the first kill of a mob that provides a raw an active letter needs drops it for certain ([M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md#rules)); `WaveDirector` puts one entry that provides it into the first wave.
- Chaos modifiers act as before: spawn rate, speed.

## What a Mob Does to Others

- **Touch:** each tick every mob is tested against the up to four players and three rigs by circles. A touch hurts through `IHordePrey.TakeTouch` if this mob's last touch of this prey is old enough. For a player that is `Health.ApplyDamage` with its gates, so the post-hit window protects from the rest of the crowd. Quell lowers the damage.
- **A touch does not interrupt** a hold: `PlayerVitals` cancels it only for damage flagged as an attack. `DamageInfo` gets that flag.
- **Death:** the resolver reports the kill; `HordeSystem` frees the mob, reports it, and rolls the drops as today (`DropRoller`, `WorldItemSpawner`).

## Forecast

- **`DoorForecast`**, a component beside each `DimensionalDoor`, holds a replicated `ForecastState`: four modifier IDs and the number of expeditions it still holds. It implements `ITreatmentForecast`; `Expedition` hands it to `PlayerCombat.EnterField`, and the attack compiler asks it once per weapon. It never touches a hit.
- **Guardians stand outside:** the spec carries the changed strength for everybody, so `HitResolver` divides it out for a target with the trait `Guardian` (`AttackSpec` keeps the forecast's two factors for that).
- **Turning:** when an expedition that somebody has entered ends, the number goes down; at zero `ForecastRules.Roll` makes a new one from the researched treatments ([edge cases](../../GDD/02_Systems/Exploration/M_Horde_Forecast.md#edge-cases)). The door's cooldown has begun by then, so nobody is inside.
- **Saved** in the section `forecast`, one state per door, with the session's expedition counter ([Door_Instances › Counting Treatments](Door_Instances.md#counting-treatments)).

## Unity C# Reference Code

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Combat;
using Armotheca.Core;
using Armotheca.Crafting;

namespace Armotheca.Exploration
{
    public enum HordeState : byte { Free, Dormant, Walking, Staggered, Swelling, Recovering }

    /// <summary>Whatever the horde goes for: a player or a planted rig.</summary>
    public interface IHordePrey
    {
        Vector3 Position { get; }
        float Radius { get; }
        bool IsStanding { get; }
        void TakeTouch(int damage, Vector3 direction, uint tick);
    }

    /// <summary>One mob of the horde on the host. Made once per index and used again. Not a component.</summary>
    public sealed class HordeMob : ITarget
    {
        public const int MaxPrey = 7;                       // four players, three rigs

        public readonly byte Index;
        public readonly uint[] TouchedAt = new uint[MaxPrey];
        public MobDefinition Definition;
        public HordeState State;
        public uint StateEndsAt;
        public Vector3 Place;
        public Vector3 Wish;                                // direction it wants to go, length 0 to 1
        public Vector3 Drift;                               // what is left of a push
        public Vector3 AimedAt;
        public int Health;
        public float SpeedFactor;                           // chaos modifier
        public float DamageFactor;                          // prestige

        private StatusBoard _statuses;

        public HordeMob(byte index) => Index = index;

        public Vector3 Position => Place;
        public float Radius => Definition.BodyRadius;
        public bool IsAlive => State != HordeState.Free;
        public TargetTraits Traits => Definition.IsBig ? TargetTraits.Big : TargetTraits.None;
        public int Armour => Definition.Armour;
        public ref StatusBoard Statuses => ref _statuses;

        public bool TakeDamage(int amount)
        {
            if (!IsAlive) return false;
            Health -= amount;
            return Health <= 0;
        }

        public void Push(Vector3 offset, float staggerSeconds)
        {
            Drift = offset;                                 // the system turns seconds into StateEndsAt
            State = HordeState.Staggered;
        }

        public void Reset(MobDefinition definition, Vector3 place, int health)
        {
            Definition = definition;
            Place = place;
            Health = health;
            State = HordeState.Walking;
            Wish = Drift = Vector3.zero;
            Array.Clear(TouchedAt, 0, TouchedAt.Length);
            _statuses.Clear();
        }
    }

    /// <summary>Where to go from every cell to reach the nearest source. Plain C#; two buffers, no allocation after the first build.</summary>
    public sealed class FlowField
    {
        private static readonly Vector2Int[] Steps =
        {
            new(1, 0), new(-1, 0), new(0, 1), new(0, -1), new(1, 1), new(1, -1), new(-1, 1), new(-1, -1),
        };

        private readonly RealmGrid _grid;
        private readonly ushort[] _distance;
        private readonly byte[] _step;                      // index into Steps, 255 for none
        private readonly int[] _queue;

        public FlowField(RealmGrid grid)
        {
            _grid = grid;
            int cells = grid.Width * grid.Depth;
            _distance = new ushort[cells];
            _step = new byte[cells];
            _queue = new int[cells];
        }

        public void Build(IReadOnlyList<IHordePrey> sources)
        {
            Array.Fill(_distance, ushort.MaxValue);
            Array.Fill(_step, byte.MaxValue);
            int head = 0, tail = 0;
            for (int i = 0; i < sources.Count; i++)
            {
                if (!sources[i].IsStanding || !_grid.TryFindWalkable(sources[i].Position, out int cell) || _distance[cell] == 0) continue;
                _distance[cell] = 0;
                _queue[tail++] = cell;
            }

            while (head < tail)
            {
                int cell = _queue[head++];
                for (int s = 0; s < Steps.Length; s++)
                {
                    // Walk backwards: whoever stands in the neighbour cell steps this way to get here.
                    if (!_grid.TryStep(cell, -Steps[s], out int from) || _distance[from] != ushort.MaxValue) continue;
                    _distance[from] = (ushort)(_distance[cell] + 1);
                    _step[from] = (byte)s;
                    _queue[tail++] = from;
                }
            }
        }

        public bool IsConnected(Vector3 place) => _grid.TryFindWalkable(place, out int cell) && _distance[cell] != ushort.MaxValue;

        public Vector3 DirectionAt(Vector3 place)
        {
            if (!_grid.TryFindWalkable(place, out int cell) || _step[cell] == byte.MaxValue) return Vector3.zero;
            Vector2Int step = Steps[_step[cell]];
            return new Vector3(step.x, 0f, step.y).normalized;
        }
    }

    /// <summary>What differs between the mobs of a horde. Stateless; the state is in the mob.</summary>
    public interface IHordeBehaviour
    {
        /// <summary>Renews Wish and State. prey is the nearest one, or null.</summary>
        void Think(HordeMob mob, IHordePrey prey, FlowField field, RealmGrid grid, uint tick, IHostClock clock);
    }

    /// <summary>What a door says about its horde. Replicated and saved.</summary>
    [Serializable]
    public struct ForecastState
    {
        public ModifierId HardElement, WeakElement, HardAction, WeakAction;
        public byte ExpeditionsLeft;

        public readonly float FactorOf(ModifierId treatment, ForecastSettings settings)
        {
            if (treatment == ModifierId.None) return 1f;
            if (treatment == HardElement || treatment == HardAction) return settings.Hardened;
            return treatment == WeakElement || treatment == WeakAction ? settings.Weak : 1f;
        }
    }

    public static class ForecastRules
    {
        /// <summary>all: the six of each group. known: which of them are researched.</summary>
        public static ForecastState Roll(in ForecastState last, IReadOnlyList<ModifierId> elements, IReadOnlyList<ModifierId> actions,
                                         Predicate<ModifierId> known, ForecastSettings settings, System.Random rng)
        {
            var next = new ForecastState { ExpeditionsLeft = (byte)settings.HoldsExpeditions };
            (next.WeakElement, next.HardElement) = RollGroup(elements, last.WeakElement, known, rng);
            (next.WeakAction, next.HardAction) = RollGroup(actions, last.WeakAction, known, rng);
            return next;
        }

        private static (ModifierId Weak, ModifierId Hard) RollGroup(IReadOnlyList<ModifierId> group, ModifierId lastWeak,
                                                                    Predicate<ModifierId> known, System.Random rng)
        {
            var weak = new List<ModifierId>();
            foreach (ModifierId id in group) if (known(id) && id != lastWeak) weak.Add(id);
            if (weak.Count == 0) foreach (ModifierId id in group) if (known(id)) weak.Add(id);   // only one is known: it may stay
            if (weak.Count == 0) weak.AddRange(group);                                          // none is known yet

            ModifierId chosen = weak[rng.Next(weak.Count)];
            ModifierId hard;
            do hard = group[rng.Next(group.Count)]; while (hard == chosen);
            return (chosen, hard);
        }
    }
}
```

- `ITarget.Statuses` returns by reference (`ref StatusBoard`), so that the resolver changes the board in place; read it that way in [_Combat_Module › Targets](../Combat/_Combat_Module.md#targets).
- `RealmGrid.TryStep` refuses a diagonal whose two sides are not both free.
- With eight steps of equal cost the field favours diagonals slightly. In open ground the straight walk of the last three metres and separation hide it.

## Testing Notes

- EditMode: a field around a wall leads every connected cell to the nearest of two sources; a source that goes down is left within a quarter of a second; a mob in a corner comes out.
- EditMode: waves of every realm and level from 0 to 8 respect size, limits and cap; no place in the Entry, the arena or off the grid.
- EditMode: `ForecastRules.Roll` over 1,000 rolls keeps the three edge cases; the same treatment is never weak twice in a row while another is known.
- EditMode: writing and reading a snapshot of 150 mobs gives positions within 3 cm; the packet stays under 1,100 bytes.
- PlayMode, two peers: the same number of mobs on both after a minute; a client that enters in the middle of a wave sees all of them; a mob killed by a client's weapon dies on both.
- Arena: 150 mobs, four players' worth of weapons, frame time and traffic noted here once measured.

## Open Technical Questions

- Whether 150 pooled bodies with a simple bob are cheap enough to draw on a Steam Deck, or need GPU instancing.
- Whether the host's tick has room for four realms at the cap. If not, realms the host player is not in renew their wishes at 5 Hz first.

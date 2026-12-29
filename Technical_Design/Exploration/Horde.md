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
- `HordeSystem`, one networked scene object per realm, tells the peers about the horde; `HordeSimulation`, a plain host class behind it, owns 150 `HordeMob`s, plain objects made once. A mob has an index from 0 to 149 and no `GameObject` on the host unless the host player is there to see it.
- **One flow field for all.** From every standing player and every rig a wave spreads over the realm's grid; each cell learns the direction to the nearest of them. All mobs read it. A path costs the same for one mob and for 150.
- `HordeMob` implements `ITarget`, so weapons treat it like any enemy ([_Combat_Module › Targets](../Combat/_Combat_Module.md#targets)).
- **Behaviours are strategies** without state (`IHordeMind`): `Swarm` and `Chaser` walk and touch, `Spitter` keeps a distance and shoots. Their state is in the mob. A brute is a chaser with `IsBig`; a mob touches unless its definition has an attack.
- Positions go out in one unreliable packet for the whole horde, everything that must not be lost in one reliable batch per tick.
- Every peer keeps a `HordeSight` per index: the host fills it from the simulation, a client from the packets. `HordeView` draws the sights with pooled local bodies, so host and client share one way of drawing.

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
| Places | Unreliable RPC with bytes: for each living mob index (1 byte), x and z (12 bits each over 128 m, so 3 cm), status mask (1 byte) | 5 per second | 750 bytes: 30 kbit/s |
| Hits | Unreliable RPC: for each mob hit since the last one index and marks (critical, dulled, burning); a big mob's health share | 10 per second, only with hits | 300 bytes: at most 24 kbit/s |
| Events | Reliable RPC per tick with changes: spawned (index, mob, place), died, moved by a jump, another state (dormant, staggered, swelling) | On change | A wave of 30: 180 bytes; a push: 2 × 2 bytes |
| Pressure level, chaos modifier | `SyncVar`s of `MobDirector`, as in the build | On change | — |

- The bytes are written into buffers that are used again (`HordePacket`) and sent as PurrNet's `ByteData`, so telling allocates nothing on the host.
- **Entering a realm late:** `OnObserverAdded` is called on the host when a player starts to observe the horde; it sends that player one reliable full state: every living mob with its type, position and state. This is the one place where state goes by RPC instead of a `SyncList`, because a `SyncList` of 150 changing structs would send reliably what is only worth sending once.
- **Clients interpolate:** with each packet a sight walks from where it is seen now to the new place within 250 ms, a little longer than until the next packet. A lost packet makes it stand for a moment. The facing follows the movement.
- **An index is used again** only two seconds after its mob has died, so a late snapshot never moves a newborn.
- **The host's own view** goes through the same sights, moved every tick.

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MobDefinition` (one per skin) | health, armour, damage, speed, body radius, `IsBig`, behaviour, body, drops | [Combat › Mobs](../../GDD/06_Balancing/Combat.md#mobs), [Mob Drops](../../GDD/06_Balancing/Combat.md#mob-drops) |
| `AttackPattern_HordeSpit`, `AttackProfile_HordeSpit`, shared by all spitters | near and far distance, warning, recovery; speed of the shot | [Combat › Mob Attacks](../../GDD/06_Balancing/Combat.md#mob-attacks) |
| `MobSpawnTable` (one per realm) | wave entries: mob, weight, from which level, most per wave | [Exploration › Waves](../../GDD/06_Balancing/Exploration.md#waves) |
| `MobSpawnTable` | ring, distance left behind, beast zones, ambusher chance | [Exploration › Mobs](../../GDD/06_Balancing/Exploration.md#mobs) |
| `PressureSettings` (one asset for all realms) | level time, wave interval and size, alive caps, beasts per wave | [Exploration › Realm Pressure](../../GDD/06_Balancing/Exploration.md#realm-pressure) |
| `ForecastSettings` | factors, expeditions per forecast | [Exploration › Horde Forecast](../../GDD/06_Balancing/Exploration.md#horde-forecast) |
| `RealmGrid` (one per realm, generated) | walkable cells, and which of them are horde ground: the Outer and the Deep Grounds | Baked from the realm's NavMesh by the greybox generator |

- **Bodies** are placeholders built by the generator (`GreyboxHorde`): a mite is low and all legs with one bright back, a shellback a plated dome as wide as it is high with a health bar, a spitter a thin stalk with a glowing sac that swells. Each body is one mesh, and all skins take their colours from one palette texture, so the whole horde shares a material.

IDs of the skins: `BrambleStalker`, `VoidSlime`, `ThornMite`, `CinderMite`, `RimeMite`, `Barkback`, `Slagback`, `Geodeback`, `Rimeback`, `Thornspitter`, `Ashspitter`, `Shardspitter`, `Hailspitter`; the ambusher is `BrambleAmbusher`, a Bramble Stalker that starts dormant.

## The Grid and the Flow Field

- **`RealmGrid`:** cells of 1 m over the realm, each blocked, walkable or horde ground, where mobs appear and waves come for players. The generator samples the baked NavMesh; ground has to lie within 0.35 m of the middle of the cell. A realm of 70 × 116 m has 8,120 cells.
- **`FlowField`** is a breadth-first spread from the cells of all sources over eight neighbours, with corners cut only where both sides are free. It keeps a distance and a direction per cell. It is rebuilt four times a second, or at once when a source appears or goes. The ways out of each cell are worked out once, so a rebuild only follows bits. Cost: about 0.15 ms per rebuild.
- **Sources** are `IPrey`: players who can fight, and planted rigs. `PreySnapshot` reads their places once per tick for all mobs. A downed player is no source, so the horde turns to whoever still stands; with no source left it stands around.
- **The last three metres** a mob walks straight at its prey, if no blocked cell lies between.
- **Brutes** use the same field; their radius is under a cell.
- **Nobody stands inside their prey:** a mob is kept at four fifths of the two radii.

## Behaviours

Each tick every mob moves; its wish (direction and state) is renewed ten times a second, a third of the horde per tick.

- **Velocity** = wish × speed × (1 − Chill) × realm challenge + separation. Separation pushes a mob out of the circles of its neighbours (`TargetField.CrowdPush`, renewed with the wish); a brute pushes and is moved only by other big ones. The result is clipped to walkable cells, sliding along blocked ones.
- **States:** `Dormant`, `Walking`, `Staggered` (a push: moved over 0.1 s, then still), `Swelling`. A spitter that recovers walks and only does not shoot. Shock stops a mob in any of them and breaks a swelling off.

| Behaviour | Wish |
| --- | --- |
| `Swarm` | The field's direction, turned by up to 45° to the side by its index and time, so mites arrive from several sides |
| `Chaser` | The field's direction |
| `Spitter` | Towards the prey beyond its far distance, away from it inside its near one, else still. With a free line and its recovery over: `Swelling`, then one mob orb at where the prey stood when the swelling began. A stagger or a shock ends the swelling without a shot |

- **Left behind:** a mob farther than the limit from every source is moved into the ring around the nearest one; clients get a jump instead of a slide.
- **Entry and Apex Arena:** nothing spawns there, everything may walk there.

## Waves

- `WaveDirector` (plain, host) replaces the wandering spawns of `MobPopulation`; beast zones and ambushers stay there. The first wave comes 5 s* after the first arrival. It holds the `PressureModel`, which gains wave size and keeps interval and alive cap.
- Every interval it makes one wave **per player** in Outer or Deep Grounds: size by level, each place filled by weight among the entries of the level, spitters and shellbacks up to their limit, beasts from their level on through `MobDirector.Spawn`. What does not fit under the alive cap is left out.
- **Places:** random points in the ring that are walkable, in the right band and connected (they have a distance in the field). Eight tries per mob, then the wave is one smaller.
- **Spread:** at most 15 mobs are spawned per tick.
- **Letter guarantee:** the first kill of a mob that provides a raw an active letter needs drops it for certain ([M_Mob_Spawning](../../GDD/02_Systems/Exploration/M_Mob_Spawning.md#rules)): `RealmDrops` keeps the list. If the raw is not in that mob's loot slots, `RealmDrops` adds it with `InventoryTransfer.TryCreate` when the mob dies, before the loot drops. What neither a beast nor an ambusher provides, `WaveDirector` promises: one such mob comes as soon as a player leaves the Entry, whatever its level.
- Chaos modifiers act as before: spawn rate, speed.

## What a Mob Does to Others

- **Touch:** each tick every mob is tested against the up to four players and three rigs by circles. A touch hurts through `IPrey.TakeHit` ([_Combat_Module › Targets](../Combat/_Combat_Module.md#targets)) if this mob's last touch of this prey is old enough. For a player that is `Health.ApplyDamage` with its gates, so the post-hit window protects from the rest of the crowd. Quell lowers the damage.
- **A touch does not interrupt** a hold: `PlayerVitals` cancels it only for damage flagged as an attack. `DamageInfo` gets that flag.
- **Loot:** a mob has a `MobInventory` ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). Its `LootSlots` are filled when it spawns: `RealmDrops` rolls the drop table with `DropRoller` from the realm's drop stream. For many mobs of the horde they stay empty. The design: [_Mob_Roster › The Mob Inventory](../../GDD/03_Entities/Mobs/_Mob_Roster.md#the-mob-inventory). How a mob that is only data has one: [Open Technical Questions](#open-technical-questions).
- **Death:** the resolver reports the kill. `MobInventory.DropLoot` puts the units into the realm's `SceneInventory`, each a `WorldItem` marked `AutoCollect`, and `HordeSimulation` frees the mob. A drop goes into the backpack of a player who walks over it ([Resource_Nodes › Technical Specifications](Resource_Nodes.md#technical-specifications)).
- **A mob that is alive when the realm goes** drops nothing.

## Forecast

- **`DoorForecast`**, a component beside each `DimensionalDoor`, holds a replicated `ForecastState`: four modifier IDs and the number of expeditions it still holds. It implements `ITreatmentForecast`; the door hands it to the `RealmState` of the realm it opens, and the realm's `HitResolver` asks for the strength of a status or an Action when a hit leaves or starts one. The damage of the hit itself never changes.
- **Guardians stand outside:** for a target with the trait `Guardian` the resolver does not ask.
- **Turning:** when an expedition that somebody has entered ends, the door calls `CountExpedition` and the number goes down; at zero `ForecastRules.Roll` makes a new one from the researched treatments ([edge cases](../../GDD/02_Systems/Exploration/M_Horde_Forecast.md#edge-cases)). The door's cooldown has begun by then, so nobody is inside.
- **Saved** in a section `forecast.<DoorId>` for each door, with the names of the modifiers and not their numbers; a forecast with an unknown name is rolled anew. The session's expedition counter has the section `expeditions` ([Door_Instances › Counting Treatments](Door_Instances.md#counting-treatments)).
- **Told:** every peer sees the replicated state change and raises `OnTurned`; `DoorRegistry` passes it to the `ForecastAnnouncer`, which writes two messages, wherever its player is.

## Unity C# Reference Code

**Status**
- The build has no `MobInventory`: `RealmDrops` rolls what a mob leaves when it dies. In the design it is rolled when the mob spawns.

As built, in `Scripts/Exploration/Domain/Horde` and `Runtime`:

| Class | Job |
| --- | --- |
| `RealmGrid` (asset) | Cells, `IsHordeGround`, `IsClear` (a straight way), `Slide` (a step along what is in the way) |
| `FlowField` | `Build(PreySnapshot)`, `DirectionAt`, `IsConnected` |
| `HordeMob` | `ITarget`; place, health, state, wish, shove, drift |
| `IHordeMind`: `ChaserMind`, `SwarmMind`, `SpitterMind` | `Think(mob, senses)`: sets the wish, or starts the swelling |
| `HordeSimulation` | Spawning, thinking in thirds, moving, touching, shooting |
| `HordeSystem`, `HordePacket`, `HordeEvent`, `HordeSight` | Telling and seeing |
| `HordeRing` | A place in the ring around somebody, for waves and for who was left behind |
| `WaveDirector`, `WavePlanner`, `PressureModel` | When a wave comes, what it holds, how large it is |
| `HordeView`, `HordeBody` | Pooled bodies: hop, swell, flash, fall |
| `ForecastState`, `ForecastRules`, `DoorForecast` | The forecast of a door |

```csharp
namespace Armotheca.Exploration
{
    /// <summary>What differs between the mobs of a horde: where they want to go. Stateless; the state is in the mob.</summary>
    public interface IHordeMind
    {
        void Think(HordeMob mob, in HordeSenses senses);
    }

    /// <summary>What a door says about its horde. Replicated and saved.</summary>
    public struct ForecastState
    {
        public ModifierId HardElement, WeakElement, HardAction, WeakAction;
        public byte ExpeditionsLeft;
        public readonly float FactorOf(ModifierId treatment, ForecastSettings settings);
    }
}
```

- `RealmGrid.Step` refuses a diagonal whose two sides are not both free.
- With eight steps of equal cost the field favours diagonals slightly. In open ground the straight walk of the last three metres and separation hide it.

## Testing Notes

- EditMode: a field around a wall leads every connected cell to the nearest of two sources; a source that goes down is left within a quarter of a second; a mob in a corner comes out.
- EditMode: waves of every realm and level from 0 to 8 respect size, limits and cap; no place in the Entry, the arena or off the grid.
- EditMode: `ForecastRules.Roll` over 1,000 rolls keeps the three edge cases; the same treatment is never weak twice in a row while another is known.
- EditMode: writing and reading a snapshot of 150 mobs gives positions within 3 cm; the packet stays under 1,100 bytes.
- EditMode: a mob drops exactly what its loot slots were filled with; the first kill for an active letter drops the raw also when the roll did not give it, and only once.
- PlayMode, two peers: the same number of mobs on both after a minute; a client that enters in the middle of a wave sees all of them; a mob killed by a client's weapon dies on both.
**Measured on 2026-12-28**, on a development Mac, in the Editor (scripts not optimised), with stalkers, mites, spitters and shellbacks of L01:

| What | Result | Target |
| --- | --- | --- |
| `HordeSimulation.Advance`, 150 mobs around one player | 0.46 ms per tick on average over 240 ticks, 0.74 ms the worst | 1 ms |
| Memory allocated by it | None (4 KB in 240 ticks, within the noise of the measurement) | None |
| Traffic, 150 mobs that nobody hits | 30 kbit/s of payload to each client | 80 kbit/s |
| Traffic, 150 mobs on two players with starter swords | 37 kbit/s, falling with the horde | 80 kbit/s |
| Frame, 150 mobs in view, two weapons with four modifiers each | 3.7 ms | — |
| Two processes: the Editor hosts, a development build joins | The client saw the same number of mobs as the host, second by second, through two waves of 150 | The same number |

**The performance probe** (`-bot perf`) in a development build on the same Mac, at 1920 × 1080, alone as host:

| What | Frame | Main thread, median and 99 % | Garbage |
| --- | --- | --- | --- |
| Workshop | 3.6 ms | 3.6 and 4.0 ms | 0.1 KB per frame |
| Four realms open, 150 mobs in each at the start, an awake guardian, realm camera | 1.6 ms | 1.6 and 2.0 ms | 0.2 KB per frame |

The first time all of it was seen, one frame took 152 ms and the next 50 ms; the second round had none above 6 ms. What it was has not been looked into.

- **Not measured:** the traffic of PurrNet's own headers, the frame time of a client that draws (the second process ran without graphics), a release build, more than two players, two players since C6, a Steam Deck, a real network with loss.

## Open Technical Questions

- How a horde mob has a `MobInventory`. The Inventory module makes every inventory a `NetworkBehaviour` whose slots replicate, but a `HordeMob` is a plain object without a `GameObject`, and the loot of 150 mobs is not in the traffic budget. No client needs to know it before the mob dies.
- Whether 150 pooled bodies with a simple bob are cheap enough to draw on a Steam Deck, or need GPU instancing.
- Whether the host's tick has room for four realms at the cap. If not, realms the host player is not in renew their wishes at 5 Hz first.

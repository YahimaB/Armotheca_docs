---
id: Performance_Architecture
type: architecture
level: cross-cutting
status: Draft
---

# Performance Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §2](../Technical_Overview.md#2-target-specifications) · **Art budgets:** [Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

The cross-cutting view of performance and scalability: where the frame time goes, what limits the session, and the structural rules that keep cost bounded as content grows. Targets are set in the Technical Overview.

**Contents:** [1. Budgets](#1-budgets) · [2. The Host Is the Bottleneck](#2-the-host-is-the-bottleneck) · [3. Update and Scheduling Rules](#3-update-and-scheduling-rules) · [4. Memory and Allocation](#4-memory-and-allocation) · [5. Loading and Rendering Structure](#5-loading-and-rendering-structure) · [6. Jobs and Burst](#6-jobs-and-burst) · [7. Process](#7-process) · [8. Scalability Matrix](#8-scalability-matrix) · [Open Technical Questions](#open-technical-questions)

---

## 1. Budgets

### Frame budget

60 FPS leaves 16.6 ms per frame. The split below is the **initial main-thread budget on the host**, on Steam Deck class hardware, in the worst supported situation. It is a proposal to be corrected by measurement (§7); its purpose is to make "too slow" a comparison against a number.

| Area | Budget (ms) | Bounded by |
| --- | --- | --- |
| Rendering (culling, batching, command submission) | 6.0 | Scene budgets in [Overview §2](../Technical_Overview.md#2-target-specifications); presentation gating (§2) |
| Gameplay scripts (movement, interaction, combat, stations, AI, directors) | 2.5 | Hard caps and per-system budgets below |
| Physics (queries, kinematic moves, NavMesh agents) | 1.5 | Non-allocating queries, layer matrix, entity caps |
| Animation | 1.5 | Animator culling, relevance gating |
| Networking (serialize, deserialize, transport) | 1.0 | Tick rate, interest management, change-only replication |
| UI | 0.7 | Event-driven updates, canvas splitting ([_UI_Module](../UI/_UI_Module.md#ugui-performance)) |
| Audio and other engine work | 0.5 | Voice limits, pooled sources |
| Headroom (incremental GC, OS, spikes) | 2.9 | — |

A remote client spends less on gameplay scripts and networking and nothing on other realms. GPU time has its own limit: the frame must also complete on the GPU within 16.6 ms at the Deck's native resolution with the Deck quality tier (§5).

### Per-system budgets

Each is in the Technical Specifications of its owner: [Movement](../Movement/_Movement_Module.md#technical-specifications), [Interaction](../Interaction/_Interaction_Module.md#technical-specifications), [Combat](../Combat/_Combat_Module.md#technical-specifications), [Horde](../Exploration/Horde.md#technical-specifications), [Mob_AI](../Exploration/Mob_AI.md#technical-specifications), [Automation](../Automation/_Automation_Module.md#technical-specifications), [Resource_Nodes](../Exploration/Resource_Nodes.md#technical-specifications), [Realm_Loading](../Exploration/Realm_Loading.md#technical-specifications) (realm memory) and [Processing](../Processing/_Processing_Module.md#technical-specifications) (station logic). Network budgets: [Network_Architecture §8](Network_Architecture.md#8-wire-format-and-budgets).

**Every cap is a hard cap enforced in code** by the system that owns it (the director refuses to spawn past the cap). A budget that is only a guideline for content is not a budget.

---

## 2. The Host Is the Bottleneck

Clients load and observe only their own surroundings ([Network_Architecture §5](Network_Architecture.md#5-interest-management)). The host simulates the workshop and every active realm while also rendering one player's view. Session scale is therefore limited by the host's frame time and memory, not by bandwidth.

```mermaid
flowchart LR
    subgraph HOSTCOST["Host cost"]
        direction TB
        SIMALL["Simulation<br/>workshop + every active realm"]
        PRESONE["Presentation<br/>only where the host player is"]
        NETALL["Replication<br/>to every client"]
    end
    subgraph CLIENTCOST["Client cost"]
        direction TB
        SIMOWN["Owner movement only"]
        PRESOWN["Presentation<br/>own surroundings"]
        NETOWN["One connection"]
    end
    CAPS["Hard caps per realm<br/>mobs, nodes, orbs"] --> SIMALL
    GATE["Presentation gating"] --> PRESONE
    IM["Scene-based interest"] --> NETALL
```

**Simulation cost is the sum over active realms.** Worst case is four occupied realms at their caps: four times the per-realm budgets of §1. The architecture bounds it in three ways:

1. **Caps are per realm and absolute** (§1).
2. **A realm exists only while it has a purpose**: it unloads when the expedition ends, and Realm Pressure advances only while occupied ([Realm_Loading](../Exploration/Realm_Loading.md)), so an empty realm inside its entry window does no spawning work.
3. **AI is time-sliced inside each realm** by its `HordeSystem` and its `MobDirector` (§3), and the way to the players is computed once for the whole horde ([Horde](../Exploration/Horde.md#the-grid-and-the-flow-field)). Per-tick AI cost is therefore bounded by the mob cap times the number of active realms, and each realm's share is measured against its own budget.

**Presentation gating.** On the host, a realm the host player is not in must cost nothing to present:

- A realm scene is authored with two roots: **Simulation** (colliders, NavMesh, spawn points, anchors) and **Presentation** (renderers, lights, reflection and light probes, ambience, environment VFX). The realm's scope exposes whether the local player is inside; the Presentation root is active only then.
- Spawned objects (mobs, nodes, drops) ask the same relevance source: their view components, Animators, particle systems and audio sources are disabled while not relevant. Animators use a culling mode that stops evaluation when not visible.
- This is safe because no rule depends on animation, VFX or audio ([Presentation_Architecture §4](Presentation_Architecture.md#4-animation-vfx-and-audio)). Hit windows and timings are tick data, so a mob that is not animated on the host still attacks on time for the clients watching it.
- On clients the gate is always open for their own realm and they have no other realm loaded, so the same code needs no host-specific branch.

**Memory** on the host is the sum of loaded realms plus the workshop and the always-resident set ([Data_Architecture §8](Data_Architecture.md#8-asset-references-and-memory)). The minimum-spec memory check is done on the host with four realms loaded.

---

## 3. Update and Scheduling Rules

| Rule | Detail |
| --- | --- |
| **Idle costs nothing** | An object with nothing to do has no enabled component with `Update`. Components enable themselves on the event that gives them work and disable when done. An early `return` at the top of `Update` still pays the call. |
| **Timers are data** | A deadline tick compared on the tick by the owning system; no per-object coroutine, `Invoke` or `UniTask.Delay` for gameplay timing ([Gameplay_Architecture §7](Gameplay_Architecture.md#7-inputs-to-rules)). |
| **Many similar objects, one loop** | Mobs, projectiles and active interactions are iterated by their director / manager over a list, instead of each object running its own `Update`. This gives one place to slice, profile and cap. |
| **Time-slicing** | AI decisions run less often than the tick: on each tick a realm's `MobDirector` processes a share of that realm's mobs ([Mob_AI](../Exploration/Mob_AI.md#unity-c-reference-code)). Path requests are queued and limited per tick. |
| **Spread bursts** | Realm population spawns a bounded number of objects per frame rather than everything at once; the door-opening sequence covers the time ([Realm_Loading](../Exploration/Realm_Loading.md)). |
| **Frequency by need** | A system states its rate in its module doc; "every frame" needs a reason. |
| **Physics queries** | Non-allocating variants with explicit layer masks and preallocated result buffers. The collision matrix enables only the layer pairs that are used. `Physics.autoSyncTransforms` stays off. Players are kinematic; no rigidbody simulation on characters. |
| **No lookups in loops** | No `GetComponent`, `Find*`, `Camera.main` or string-keyed Animator / shader access in per-frame or per-tick code; cache references and hashed IDs at spawn. |

---

## 4. Memory and Allocation

**Steady-state gameplay allocates nothing on the managed heap.** Allocation is allowed during loading, scene transitions and UI opening; it is not allowed in anything that runs per frame or per tick during play.

| Source of garbage | Rule |
| --- | --- |
| Physics and overlap results | Non-allocating APIs with reusable buffers |
| Collections | Preallocated with capacity and reused (`Clear`, not `new`); pooled temporary lists for one-off needs |
| LINQ, `foreach` over interfaces, closures capturing locals, `params` arrays | Not used in hot paths |
| Boxing (struct through `object` or a non-generic interface, enum as dictionary key without a comparer) | Avoided; value objects implement `IEquatable<T>` |
| Strings | No concatenation or formatting per frame; TextMeshPro numeric `SetText`; logs compiled out of release |
| Delegates | Subscribed once and cached; no lambda allocation per call |
| Async | UniTask (struct-based); no `Task` |

**Pooling**

| What | Mechanism | Prewarmed |
| --- | --- | --- |
| Networked objects (mobs, drops, world items) | PurrNet's pooling; pooled objects are re-injected on each spawn ([Dependency_Injection](../Core/Dependency_Injection.md#networking)) | At realm load, to the cap |
| Local visuals (orb projectiles, hit VFX, one-shot audio sources, UI widgets) | `UnityEngine.Pool` object pools owned by the service or view that uses them | At scene load |
| Temporary collections | Pooled lists and sets, returned in the same method | — |

- A pooled object **resets completely** on release: state, timers, visuals and subscriptions ([Application_Architecture §7](Application_Architecture.md#7-errors-logging-and-teardown)).
- Pools are owned by a scope (realm pools by `RealmScope`) and disposed with it.
- **Incremental garbage collection** stays enabled so that the allocation that does happen is collected in slices.
- After a realm unloads, unused assets are released during the door's cooldown, when a short hitch is hidden.

---

## 5. Loading and Rendering Structure

**Loading**

- Realm scenes load asynchronously and additively; the door-opening sequence is the loading screen (Realm_Loading).
- Scene objects do no heavy work in `Awake` / `Start`; anything expensive is baked (NavMesh, lighting, occlusion data) or deferred and sliced.
- Shader variants used by gameplay are prewarmed at boot so the first appearance of an effect does not compile a shader mid-combat.
- The always-resident asset set is kept small (Data_Architecture §8).

**Rendering** (URP, stack in [Overview §1](../Technical_Overview.md#1-technology-stack-decided))

- All materials use SRP Batcher-compatible shaders (URP Lit or Shader Graph). Per-renderer `MaterialPropertyBlock`s break SRP batching and are limited to a few hero objects (a weapon's quality glow), never used for crowds or environment.
- Material count is kept low through trim sheets and atlases ([Overview §2](../Technical_Overview.md#2-target-specifications), [Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)); environment geometry is static and baked-lit, with light probes for dynamic objects.
- **Quality tiers are data**: one URP asset per tier (Desktop, Deck) that scales render scale, shadow distance and cascades, anti-aliasing and post-processing. Gameplay code never branches on platform.
- LODs and polygon budgets per asset are in the Modeling Guidelines; the scene totals are in Overview §2.

---

## 6. Jobs and Burst

GameObjects and `MonoBehaviour`s are the default (Overview §1). Jobs + Burst are an optimisation for an isolated hot spot, admitted only when all of these hold:

1. A profile on target hardware shows the system exceeding its budget.
2. Cheaper fixes were tried first: lower frequency, time-slicing, an early-out, a better data layout.
3. The work is data-parallel over plain structs with no managed references.
4. The jobified code sits behind the same interface as the code it replaces, with the same EditMode tests.

No system starts out with jobs. The first candidate is the horde's steering and separation if 150 mobs exceed the budget of [Horde](../Exploration/Horde.md#technical-specifications); its data is laid out for that. The second is orb flight.

---

## 7. Process

Performance is verified, not assumed.

| Practice | Detail |
| --- | --- |
| **Reference hardware** | Minimum-spec PC ([Overview §2](../Technical_Overview.md#2-target-specifications)) and a Steam Deck; numbers from the Editor are not accepted |
| **Instrumentation** | One `ProfilerMarker` per system named in §1, so budgets are read directly in the Profiler and in captured data |
| **Stress scenes** | Sandbox scenes that hold each planned limit of §8, on a host with 3 clients |
| **Allocation tests** | PlayMode tests that run a steady-state scenario for a few hundred frames and assert zero managed allocation in gameplay markers |
| **Milestone gate** | At the end of each phase the stress scenes are measured against §1 on both reference machines; a miss is a blocking defect for the milestone, not a polish task |
| **Memory snapshots** | Main menu, workshop, and host with four realms, compared with the previous milestone |
| **Network capture** | 4-player worst case against [Network_Architecture §8](Network_Architecture.md#8-wire-format-and-budgets) |

Order of work when a budget is missed: measure → reduce frequency or count → remove allocation → improve data layout → jobs (§6). Micro-optimising unmeasured code is not done.

---

## 8. Scalability Matrix

What happens when each dimension grows, and where the limit is.

| Dimension | Planned limit | Cost model | First limit reached | Mitigation in place |
| --- | --- | --- | --- | --- |
| Players | 4 | Host upload and replication grow per client; characters are cheap | Host upload | Scene-based interest, change-only replication |
| Concurrent realms | 4 | Host simulation and memory grow linearly | Host memory, then host CPU | Unload on empty, per-realm memory budget, presentation gating, AI slicing per realm |
| Horde mobs per realm | 150 | One flow field, steering and touch per mob, one snapshot packet per client | Host CPU, then host upload with four players in realms at the cap | Mobs as data, no agents, no networked objects, no colliders |
| Beasts and guardians per realm | 8 + 1 | AI, NavMesh agents, animation, transform replication | Host CPU | Hard cap in `MobDirector`, staggered AI |
| Pieces per building floor | 80, and 60 links, on up to five floors | Host tick only while a station works; one link and one neighbour loop per floor | Draw calls | Cap per floor, idle-costs-nothing rule |
| Pattern weapons on the wall | 300 | Drawn, never updated | Draw calls | One baked mesh per weapon, distance cut |
| Nodes per realm | 40 | Static colliders; cost only while harvested | Draw calls | Cap, idle-costs-nothing rule |
| Orbs | 160 per session | Local kinematic flight on every peer, host hit tests against the realm's target field | Wall casts | Pooled, event-replicated, no networked object |
| Active letters, stations | Small, fixed by design | Event-driven; no per-frame cost when idle | — | — |
| Content (realms, mobs, materials, recipes) | Grows through production | Build size and resident set; no runtime cost for content that is not loaded | Resident memory | Asset reference rules ([Data_Architecture §8](Data_Architecture.md#8-asset-references-and-memory)) |
| Code size | Grows through production | Compile and iteration time | Editor iteration | One assembly per module, so a change recompiles only its dependents ([Module_Architecture §1](Module_Architecture.md#1-assemblies)) |

Raising any planned limit is a design change that starts here: recompute the host worst case, then confirm with the matching stress scene.

---

## Open Technical Questions

- Confirm the frame budget split of §1 after the first measurements on a Steam Deck (end of Phase 1).
- If four realms at the mob cap exceed the gameplay budget, one host-wide scheduler for all hordes and directors (flat cost, slower decisions) is the next step; it is not built before that measurement.
- Realm loading strategy (fixed authored offsets, selected in [Realm_Loading](../Exploration/Realm_Loading.md#architecture--implementation-approaches), or separate physics scenes) changes the physics and culling cost model: [Overview §5](../Technical_Overview.md#5-open-technical-decisions).
- Occlusion culling for additively loaded realm scenes at remote offsets needs a test before level art relies on it.
- Evaluate URP's GPU Resident Drawer for static realm environments once a realm reaches its triangle budget.

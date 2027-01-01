---
id: Performance_Architecture
type: architecture
level: cross-cutting
status: Draft
---

# Performance Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §2](../Technical_Overview.md#2-target-specifications) · **Art budgets:** [Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

The cross-cutting view of performance and scalability: where the frame time goes, what limits the session, and the structural rules that keep cost bounded as content grows. Targets are set in the Technical Overview.

Little in the build costs frame time yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md)). The budgets and the rules below are what every system that returns is held to; the sections about realms, mobs and loading wait.

**Contents:** [1. Budgets](#1-budgets) · [2. The Host Is the Bottleneck](#2-the-host-is-the-bottleneck) · [3. Update and Scheduling Rules](#3-update-and-scheduling-rules) · [4. Memory and Allocation](#4-memory-and-allocation) · [5. Loading and Rendering Structure](#5-loading-and-rendering-structure) · [6. Jobs and Burst](#6-jobs-and-burst) · [7. Process](#7-process) · [8. Scalability Matrix](#8-scalability-matrix) · [Open Technical Questions](#open-technical-questions)

---

## 1. Budgets

60 FPS leaves 16.6 ms per frame. The split below is the **initial main-thread budget on the host**, on Steam Deck class hardware, in the worst supported situation. It is a proposal to be corrected by measurement (§7); its purpose is to make "too slow" a comparison against a number.

| Area | Budget (ms) | Bounded by |
| --- | --- | --- |
| Rendering (culling, batching, command submission) | 6.0 | Scene budgets in [Overview §2](../Technical_Overview.md#2-target-specifications) |
| Gameplay scripts | 2.5 | Hard caps and per-system budgets |
| Physics (queries, kinematic moves) | 1.5 | Non-allocating queries, layer matrix, entity caps |
| Animation | 1.5 | Animator culling |
| Networking (serialize, deserialize, transport) | 1.0 | Tick rate, interest management, change-only replication |
| UI | 0.7 | Event-driven updates |
| Audio and other engine work | 0.5 | Voice limits, pooled sources |
| Headroom (incremental GC, OS, spikes) | 2.9 | — |

A remote client spends less on gameplay scripts and networking. GPU time has its own limit: the frame must also complete on the GPU within 16.6 ms at the Deck's native resolution.

**Every cap is a hard cap enforced in code** by the system that owns it. A budget that is only a guideline for content is not a budget. Each system states its own budget in the Technical Specifications of its module doc. Network budgets: [Network_Architecture §8](Network_Architecture.md#8-wire-format-and-budgets).

---

## 2. The Host Is the Bottleneck

Clients observe what the host sends; the host simulates everything while also rendering one player's view. Session scale is therefore limited by the host's frame time and memory, not by bandwidth.

How that cost is bounded per realm, and how the host avoids presenting what its own player cannot see, is not back: it returns with Exploration.

---

## 3. Update and Scheduling Rules

| Rule | Detail |
| --- | --- |
| **Idle costs nothing** | An object with nothing to do has no enabled component with `Update`, and no tick: a host component runs `HostTick` only between `StartHostTick` and `StopHostTick`. An early `return` at the top of `Update` still pays the call. |
| **Timers are data** | A deadline tick compared on the tick by the owning system; no per-object coroutine, `Invoke` or `UniTask.Delay` for gameplay timing ([Gameplay_Architecture §7](Gameplay_Architecture.md#7-inputs-to-rules)). |
| **Many similar objects, one loop** | Objects that come in numbers are iterated by their manager over a list, instead of each running its own `Update`. This gives one place to slice, profile and cap. |
| **Frequency by need** | A system states its rate in its module doc; "every frame" needs a reason. |
| **Physics queries** | Non-allocating variants with explicit layer masks and preallocated result buffers. The collision matrix enables only the layer pairs that are used. |
| **No lookups in loops** | No `GetComponent`, `Find*`, `Camera.main` or string-keyed Animator / shader access in per-frame or per-tick code; cache references and hashed IDs at spawn. |

---

## 4. Memory and Allocation

**Steady-state gameplay allocates nothing on the managed heap.** Allocation is allowed during loading, scene transitions and UI opening; it is not allowed in anything that runs per frame or per tick during play.

| Source of garbage | Rule |
| --- | --- |
| Physics and overlap results | Non-allocating APIs with reusable buffers |
| Collections | Preallocated with capacity and reused (`Clear`, not `new`) |
| LINQ, `foreach` over interfaces, closures capturing locals, `params` arrays | Not used in hot paths |
| Boxing (struct through `object` or a non-generic interface) | Avoided; value objects implement `IEquatable<T>` |
| Strings | No concatenation or formatting per frame; logs kept out of hot paths |
| Delegates | Subscribed once and cached; no lambda allocation per call |
| Async | UniTask (struct-based); no `Task` |

What runs per frame today is small, and all but what is named here allocates nothing. In play: the local character and the camera ([_Movement_Module › Technical Specifications](../Movement/_Movement_Module.md#technical-specifications)); the local player's reading of the interact buttons, with a scan for the target ten times a second ([_Interaction_Module › Technical Specifications](../Interaction/_Interaction_Module.md#technical-specifications)); the progress bar's comparison; the comparison in the marker of every station and in the flame of every station with a fire ([_Processing_Module › Events](../Processing/_Processing_Module.md#events)); and the labels above teammates and stations, turned when the camera has moved. Behind a screen: the keeper of the selection. On the host: the check of the inventories' clocks ten times a second, one comparison per stack ([_Inventory_Module › Technical Specifications](../Inventory/_Inventory_Module.md#technical-specifications)); the time of the merchant's next goods, one comparison; and whether a player has come who is remembered. The countdown above the merchant's stall writes one text a second. Once a minute, and soon after something important, the host takes a save in one frame ([_Core_Module › Saving](../Core/_Core_Module.md#saving)); with 60 pieces and a hundred loose stacks that held up the frame for 2.3 ms in the Editor on 2027-01-01 (`SaveSpeedTests`). Behind the backpack: the details of the selected stack, which follow a running clock, and the reading of the drop button. Test content adds, on the host, the tick that lays the test items anew ([_Inventory_Module › Test Content](../Inventory/_Inventory_Module.md#test-content)). For the whole application: `InputBindings.Tick`, one comparison while no new button is awaited. Outside play: `LanLobbyProvider.Tick` reads a socket while a lobby is published, and a lobby change sends the member list as a new array.

The first pooled networked object is the loose stack ([_Inventory_Module › The Scene Inventory](../Inventory/_Inventory_Module.md#the-scene-inventory)): PurrNet's own pool, switched on for the prefab in `Settings_NetworkPrefabs`. A pooled networked object is injected anew on every spawn ([Dependency_Injection](../Core/Dependency_Injection.md#networking)). Pooling of local visuals is not back: the look of a unit is built anew when the unit changes.

---

## 5. Loading and Rendering Structure

Not back: how realms load, what is baked, and the quality tiers return with the first scene that has art in it. The stack is in [Overview §1](../Technical_Overview.md#1-technology-stack-decided), the scene totals in [Overview §2](../Technical_Overview.md#2-target-specifications), the budgets per asset in the [Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md).

---

## 6. Jobs and Burst

GameObjects and `MonoBehaviour`s are the default (Overview §1). Jobs + Burst are an optimisation for an isolated hot spot, admitted only when all of these hold:

1. A profile on target hardware shows the system exceeding its budget.
2. Cheaper fixes were tried first: lower frequency, time-slicing, an early-out, a better data layout.
3. The work is data-parallel over plain structs with no managed references.
4. The jobified code sits behind the same interface as the code it replaces, with the same EditMode tests.

No system starts out with jobs.

---

## 7. Process

Performance is verified, not assumed.

| Practice | Detail |
| --- | --- |
| **Reference hardware** | Minimum-spec PC ([Overview §2](../Technical_Overview.md#2-target-specifications)) and a Steam Deck; numbers from the Editor are not accepted |
| **Instrumentation** | One `ProfilerMarker` per system named in §1, so budgets are read directly in the Profiler |
| **Measuring** | The build is measured against §1 on both reference machines in later phases. It is not measured now, and no milestone waits on it |
| **Network capture** | 4-player worst case against [Network_Architecture §8](Network_Architecture.md#8-wire-format-and-budgets) |

Order of work when a budget is missed: measure → reduce frequency or count → remove allocation → improve data layout → jobs (§6). Micro-optimising unmeasured code is not done.

None of these practices has run on the `rebuild` branch. The owner of the game decided on 2026-12-30 that there is no performance gate for now: measuring on the reference machines is kept for later phases.

---

## 8. Scalability Matrix

What happens when each dimension grows, and where the limit is.

| Dimension | Planned limit | Cost model | First limit reached | Mitigation in place |
| --- | --- | --- | --- | --- |
| Players | 4 (`NetworkSettings.MaxPlayers`; the host refuses a fifth) | Host upload and replication grow per client | Host upload | Scene-based interest, change-only replication |
| Code size | Grows through production | Compile and iteration time | Editor iteration | One assembly per module, so a change recompiles only its dependents ([Module_Architecture §1](Module_Architecture.md#1-assemblies)) |

The rows for realms, mobs, building pieces, nodes, orbs and content return with their systems. Raising any planned limit is a design change that starts here.

---

## Open Technical Questions

- Confirm the frame budget split of §1 after the first measurements on a Steam Deck.

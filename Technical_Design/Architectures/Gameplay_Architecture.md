---
id: Gameplay_Architecture
type: architecture
level: mechanics
status: Draft
---

# Gameplay Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3](../Technical_Overview.md#3-architecture-principles) · **Design:** [Core_Loop](../../GDD/00_Overview/Core_Loop.md) · **Modules:** [_Module_Map](../_Module_Map.md)

The mechanics-level view: the one shape every mechanic is built in, how entities are composed, and how modules cooperate. Rules and tuning stay in the GDD and balancing sheets; each mechanic's implementation stays in its module doc.

Three mechanic modules are back ([_Module_Map](../_Module_Map.md#modules)): Movement, which the host does not decide ([Network_Architecture §3](Network_Architecture.md#3-command-pipeline)), Interaction, the first the host decides, and Inventory. The examples are from Core, Networking, Movement, Interaction and Inventory.

**Contents:** [1. The Mechanic Slice](#1-the-mechanic-slice) · [2. Pattern per Module](#2-pattern-per-module) · [3. Entity Composition](#3-entity-composition) · [4. Items Are Data](#4-items-are-data) · [5. State Machines](#5-state-machines) · [6. Cross-Module Collaboration](#6-cross-module-collaboration) · [7. Inputs to Rules](#7-inputs-to-rules) · [8. Extension Recipes](#8-extension-recipes) · [Testing Notes](#testing-notes)

---

## 1. The Mechanic Slice

Every mechanic is a vertical slice through the [layers of a module](Module_Architecture.md#4-inside-a-module) with the same five parts. Learning one mechanic is learning all of them.

| Part | Kind | Responsibility | Never does |
| --- | --- | --- | --- |
| **Definition** | ScriptableObject | Static design data, identified by ID | Hold runtime state |
| **Rules** | Static pure functions, or small plain C# objects that keep only their own progress | Decide: given model, input, definition, tick and RNG, return a result | Read clocks, physics, network or scene; change anything outside the model they are given |
| **Model** | Plain C# class or struct | Hold authoritative runtime state on the host; apply results | Know about replication or views |
| **Authority** | `NetworkBehaviour` derived from `AbstractInjectedNetworkBehaviour` | Guard intents, call rules, apply to model, replicate, raise events | Contain the rule itself |
| **View** | `MonoBehaviour` | Show state and events on every peer | Change game state |

This is **functional core, imperative shell**: the first three parts are the core and are tested in EditMode with `new`; the last two are the shell and are tested in PlayMode with a host and a client. A rule inside the shell cannot be unit-tested and is tied to the network library.

The lobby has this shape without being a mechanic: `NetworkSettings` is its definition, `LobbyRoster` its rules and model in one plain class, `LobbyService` its authority. `SessionTests` test the roster with `new` ([_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes)).

What the shell of every mechanic does:

- The RPC is private and wrapped by a public method named after the player's action; callers never see networking.
- Replicated state (`SyncVar`) and the cosmetic event (`ObserversRpc`, unreliable) are separate, per [Network_Architecture §4](Network_Architecture.md#4-replication-primitives).
- Presentation subscribes to C# events, never to the `SyncVar` directly, so the replication mechanism can change without touching views.
- Subscriptions made on spawn are removed on despawn, because pooled objects spawn again.
- What only the host does goes into `OnHostSpawned`, `OnHostDespawned` and `HostTick` of the base class ([Dependency_Injection](../Core/Dependency_Injection.md#unity-c-reference-code)).

---

## 2. Pattern per Module

| Module | Central pattern |
| --- | --- |
| [Movement](../Movement/_Movement_Module.md#architecture--implementation-approaches) | **State** pattern: one class per movement state over a plain motor, and a plain machine that alone changes the state |
| [Interaction](../Interaction/_Interaction_Module.md#architecture--implementation-approaches) | **Contracts with options:** a target writes what it offers a player now, and one pair of components per character turns a button into an intent and carries it out |
| [Inventory](../Inventory/_Inventory_Module.md#architecture--implementation-approaches) | **One model, one mover:** every inventory is a number of slots over a replicated list, and one host service carries out every move in one order |

The pattern of every other gameplay module returns with the module.

---

## 3. Entity Composition

Entities are prefabs composed from small components, one concern each (composition over inheritance). There is no `Player` class, no `Entity` base class and no "god object" that other code reaches through.

Composition rules:

- **Components find each other through serialized references on the prefab**, assigned in the Inspector. No `GetComponent` in `Update`. No `FindObjectOfType`, no lookup by tag or name: they are slow, order-dependent and break across scenes. No `SendMessage`, `Invoke` or string-based reflection: the compiler cannot check them.
- **References follow the module graph.** A component of a higher module may reference a component of a lower one on the same prefab; the reverse goes through an event or a Core interface ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)).
- **Capabilities are interfaces.** Code asks for what something can do, never for what it is.
- **Variation is prefab variants and data**, not subclasses.
- **Input is read only on the owner** (`isOwner`), authority code runs only on the host (`isServer`), views run everywhere. One prefab serves all three roles.

The one entity that is back is the player character ([_Movement_Module › The Player Character](../Movement/_Movement_Module.md#the-player-character)). What the later modules add to it comes back with them.

---

## 4. Items Are Data

An item is a value, not an object. This is the Flyweight pattern: all shared data lives in the definition, and a unit, one piece of an item, carries only what differs ([Items](../Inventory/Items.md)).

- **A unit is one `ItemValue`, and equal units that lie together are one `ItemStack`.** Both live in Core, so that every module can read them without referencing Inventory.
- **Item values are immutable.** A rule produces a new value from an old one; it never edits in place, so a value that was replicated is never silently different on the host.
- **The look of a unit** is built locally from its definition and is not networked.

- **Where a unit is** is an inventory: a slot of a group, or a loose stack in a scene, which is the one case in which a stack is an object ([_Inventory_Module](../Inventory/_Inventory_Module.md)).

---

## 5. State Machines

State machines are the main tool for time-dependent behaviour. The form is chosen by how much behaviour each state carries.

| Form | Use when | Built example |
| --- | --- | --- |
| `enum` + the transitions in one class | Few states, transitions are the whole behaviour | `SessionState` in `SessionService` |
| **State pattern** (class per state) | States have substantial enter / update / exit logic and private data | The movement states ([_Movement_Module](../Movement/_Movement_Module.md#states)) |
| **Data-driven FSM** (shared states, behaviour selected by data) | Many entities share a graph but differ in parameters or strategy | None yet |

These rules apply to the machines of game state:

1. **The host runs the machine.** Clients never transition on their own.
2. **Replicate the state ID and its start or deadline tick**, nothing else. Everything a client shows is derived from those two values, which also makes late join trivial.
3. **Transitions are functions of (state, event, tick)** and live in the domain, so the whole graph is unit-tested without a scene.
4. **Illegal transitions are rejected explicitly** (and asserted in development), not ignored by a missing `case`.
5. **One machine per concern.**

`SessionState` is not game state: every peer has its own, and it follows what the connection does ([Application_Architecture §4](Application_Architecture.md#4-application-flow)).

The movement machine is the exception to the first rule: its owner runs it, and the state ID alone is replicated ([_Movement_Module › Networking](../Movement/_Movement_Module.md#networking)).

---

## 6. Cross-Module Collaboration

No module orchestrates the others; each reacts to events or calls downward, as the dependency rules require. When to call, raise an event or declare a port: [Module_Architecture §3](Module_Architecture.md#3-dependency-rules).

The one crossing that is built: Networking knows when a player leaves, and Core knows what players hold ([_Core_Module › Leases](../Core/_Core_Module.md#leases)).

Rules for events:

1. **Events are raised by the owner of the state, after the state has changed**, on every peer, with the data subscribers need so they do not have to query back.
2. **Events are notifications, not requests.** A subscriber may not veto or alter the change. If the outcome depends on another module's answer, that is a port query made before the mutation.
3. **Subscribers are independent.** Correctness never depends on subscriber order.
4. **No global event channel.** To hear about an object you hold a reference to it or to the aggregate that owns it (a service, a manager, an [anchor](../Core/Dependency_Injection.md#binding-a-port-to-its-implementer)).

---

## 7. Inputs to Rules

Rules stay pure by receiving everything they would otherwise fetch. That makes every rule deterministic, reproducible and equal on every peer.

| A rule needs | The shell provides | Never |
| --- | --- | --- |
| Current time | Host tick as a parameter; durations converted from seconds once, by `IHostClock` | `Time.time`, `Time.deltaTime`, `DateTime.Now` |
| Randomness | A host-seeded `System.Random` stream | `UnityEngine.Random`, client rolls |
| Spatial facts (who is in range, what was hit) | Results of non-allocating physics queries run by the shell | `Physics.*` inside rules |
| Design values | The definition | Literals in code |
| Who acts | A plain player ID value (`ulong`) | `PlayerID`, `NetworkIdentity` |

Timers are values, not components: a deadline tick stored in the model and compared on the tick. This costs nothing while waiting, survives being read by a late joiner, and needs no coroutine or `Invoke`.

---

## 8. Extension Recipes

Not back: what a new material, mob, realm, station or weapon touches returns with the systems that hold them.

---

## Testing Notes

- **EditMode, per mechanic:** rules as table-driven tests (inputs → expected result), state-machine transition tables including illegal transitions.
- **PlayMode, per mechanic:** the [Definition of Done](../../Development_Phases/Development_Roadmap.md#networking-first-principle) with host + client.

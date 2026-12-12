---
id: Gameplay_Architecture
type: architecture
level: mechanics
status: Draft
---

# Gameplay Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3](../Technical_Overview.md#3-architecture-principles) · **Design:** [Core_Loop](../../GDD/00_Overview/Core_Loop.md) · [_Feature_List](../../GDD/01_Features/_Feature_List.md) · **Modules:** [_Module_Map](../_Module_Map.md) · **Related:** [Module_Architecture](Module_Architecture.md) · [Network_Architecture](Network_Architecture.md) · [Data_Architecture](Data_Architecture.md)

The mechanics-level view: the one shape every mechanic is built in, the pattern each module uses, how entities are composed, and how modules cooperate across the core loop. Rules and tuning stay in the GDD and balancing sheets; each mechanic's implementation stays in its module doc.

---

## 1. The Mechanic Slice

Every mechanic is a vertical slice through the [layer model](Global_Architecture.md#4-layer-model) with the same five parts. Learning one mechanic is learning all of them. The example is the anvil: a [`Workstation`](../Processing/_Processing_Module.md#unity-c-reference-code) whose definition lists one timing-strike step.

```mermaid
classDiagram
    direction LR
    class TimingStrikeSettings {
        <<Definition>>
        +RequiredStrikes
        +SweetSpotWindow
        +CreateStep(clock) IProcessStep
    }
    class TimingStrikeStep {
        <<Rules plain C#>>
        +Press(timing, quality) StepResult
    }
    class QualityAccumulator {
        <<Model host only>>
        +Add(delta)
        +Final(settings) int
    }
    class Workstation {
        <<Authority NetworkBehaviour>>
        -SyncVar~StationState~ state
        -RequestPress(timing) ServerRpc
        +OnStateChanged event
        +OnStrikeFeedback event
    }
    class StationView {
        <<View MonoBehaviour>>
        sparks, sound, glow
    }
    Workstation --> TimingStrikeStep : 2 evaluate
    TimingStrikeStep --> QualityAccumulator : 3 apply
    Workstation --> QualityAccumulator : owns
    TimingStrikeStep --> TimingStrikeSettings : reads
    StationView --> Workstation : 5 subscribes
    note for Workstation "1 guard the intent, 4 replicate the result"
```

| Part | Kind | Responsibility | Never does |
| --- | --- | --- | --- |
| **Definition** | ScriptableObject | Static design data, identified by ID | Hold runtime state |
| **Rules** | Static pure functions, or small plain C# objects that keep only their own progress (a process step, a movement state, an attack) | Decide: given model, input, definition, tick and RNG, return a result | Read clocks, physics, network or scene; change anything outside the model they are given |
| **Model** | Plain C# class or struct | Hold authoritative runtime state on the host; apply results | Know about replication or views |
| **Authority** | `NetworkBehaviour` | Guard intents, call rules, apply to model, replicate, raise events | Contain the rule itself |
| **View** | `MonoBehaviour` | Show state and events on every peer | Change game state |

This is **functional core, imperative shell**: the first three parts are the core and are tested in EditMode with `new`; the last two are the shell and are tested in PlayMode with a host and a client.

A mechanic does not need one class per part. The selected approaches share the shell where behaviour is shared (one `Workstation` for seven stations, one `PlayerCombatController` for every weapon category) and vary the rules (`IProcessStep`, `IAttack`, `IMobArchetype`).

### Reference Code

The module docs keep their samples as plain `MonoBehaviour`s so the rules stay readable ([Technical Overview §3](../Technical_Overview.md#3-architecture-principles)). This skeleton shows the network shell that goes around such a sample, for the press path of the `Workstation`. Members that are the same as in [_Processing_Module](../Processing/_Processing_Module.md#unity-c-reference-code) are omitted; values are in [M_Processing_Mini_Game](../../GDD/02_Systems/Processing/M_Processing_Mini_Game.md).

```csharp
using System;
using PurrNet;
using VContainer;
using Armotheca.Core;
using Armotheca.Interaction;

namespace Armotheca.Processing
{
    // ---- Core of the slice: no Unity behaviour, no PurrNet (see _Processing_Module) ----
    //   TimingStrikeSettings   definition: values from the balancing sheet
    //   TimingStrikeStep       rule: judges one press and reports a quality delta
    //   QualityAccumulator     model: the quality gathered so far

    // ---- Shell: guard, evaluate, apply, replicate ----------------------------------
    public sealed class Workstation : AbstractInjectedNetworkBehaviour, IInstantInteractable, IContinuousInteractable, IPlayerBound
    {
        private readonly SyncVar<StationState> _state = new();   // what every peer, including late joiners, must know

        [Inject] private PlayerBindings _playerBindings;

        private readonly QualityAccumulator _quality = new();    // host only
        private ulong _worker = NoWorker;                         // host only: the lease on this station

        public event Action<StationState> OnStateChanged;        // presentation subscribes
        public event Action<float> OnStrikeFeedback;

        protected override void OnSpawned(bool asServer)
        {
            if (asServer) _playerBindings.Register(this);         // the lease is released if its holder leaves
            else _state.onChanged += RaiseStateChanged;
        }

        protected override void OnDespawned(bool asServer)
        {
            if (asServer) _playerBindings.Unregister(this);
            else _state.onChanged -= RaiseStateChanged;
        }

        /// <summary>Called by the local player's mini-game view.</summary>
        public void Strike(float normalizedTiming) => RequestPress(normalizedTiming);

        [ServerRpc(requireOwnership: false)]
        private void RequestPress(float normalizedTiming, RPCInfo info = default)
        {
            if (!TryGetInteractor(info.sender, out IInteractor interactor)) return;       // 1 guard: sender, reach
            if (CurrentStep is not IPressStep step) return;                               // 1 guard: state
            if (CanWork(interactor) != BlockedReason.None) return;                        // 1 guard: lease

            _worker = interactor.PlayerId;
            StepResult result = step.Press(normalizedTiming, _quality);                    // 2 evaluate, 3 apply
            if (result.Completed) CompleteStep();                                         // 3 apply
            _state.value = State;                                                          // 4 replicate state
            ShowStrike(result.Feedback);                                                  // 4 replicate cosmetic event
        }

        [ObserversRpc(Channel.Unreliable)]
        private void ShowStrike(float feedback) => OnStrikeFeedback?.Invoke(feedback);

        private void RaiseStateChanged(StationState value) => OnStateChanged?.Invoke(value);

        public void ReleasePlayer(ulong playerId)
        {
            if (_worker == playerId) _worker = NoWorker;
        }

        // State, CurrentStep, CanWork, CompleteStep, the options and the hold path: as in _Processing_Module.
        // TryGetInteractor resolves the sender's PlayerCarrier and checks reach.
    }
}
```

What the skeleton fixes for every mechanic:

- The RPC is private and wrapped by a public method named after the player's action; callers never see networking.
- Replicated state (`SyncVar`) and the cosmetic event (`ObserversRpc`, unreliable) are separate, per [Network_Architecture §4](Network_Architecture.md#4-replication-primitives).
- Presentation subscribes to C# events, never to the `SyncVar` directly, so the replication mechanism can change without touching views.
- Subscriptions made on spawn are removed on despawn, because pooled objects spawn again.

---

## 2. Pattern per Module

The structural pattern each module uses (the approach selected in its own doc) and why it fits.

| Module | Central pattern | Why |
| --- | --- | --- |
| [Movement](../Movement/_Movement_Module.md) | **State** pattern behind a context interface: one class per movement state, plain motor, lock set | Each move has its own enter / tick / exit and transition rules; a new move is a new class, testable without a scene |
| [Interaction](../Interaction/_Interaction_Module.md) | **Interface contracts** with options, an `IInteractor` context and one **central interactor**; shared `ItemSocket` | Any object becomes interactable by implementing a contract and may offer several actions; place and take exist once |
| [Combat](../Combat/_Combat_Module.md) | **Strategy** + **Factory Method**: an attack profile creates its `IAttack`; damage gates; one orb system; `IDamageable` as the hit contract | Weapon categories differ in behaviour, weapons of one category differ only in data; new categories need no controller change |
| [Crafting](../Crafting/_Crafting_Module.md) | **Pure functions over value objects** (`WeaponAssembler`, `QualityRules`, `WeaponComponentData`), categories as weapon type data | Assembly is a calculation; determinism lets clients recompute derived stats |
| [Processing](../Processing/_Processing_Module.md) | **Template shell + Strategy**: one `Workstation` state machine with composed `IProcessStep`s | Stations share loading, output, locking and replication and differ only in how the work is performed |
| [Orders](../Orders/_Orders_Module.md) | **Data-driven archetypes** + **Specification** (ordered criteria, one evaluator per kind) | New clients and criteria are data plus one evaluator; validation is one pure function |
| [Progression](../Progression/_Progression_Module.md) | **Data-driven tier ladder**, wallet and generic **offers** with one purchase rule | Tiers, doors and blueprints are bought by the same rule; prices change without code |
| [Endgame](../Endgame/_Endgame_Module.md) | **Phase state machine** over a data-defined sequence that reuses process steps | A multi-step sequence with per-phase failure and retry, without a second copy of the mini-games |
| [Exploration](../Exploration/_Exploration_Module.md) | Pure **expedition model** behind the door; **Director** (`MobDirector`) for pacing and AI scheduling; **FSM with archetype strategies** and a phase controller for guardians; **seeded placement planner** | Lifecycle, pacing, behaviour and placement are separate concerns with separate owners |
| [UI](../UI/_UI_Module.md) | **Passive View** + presenter ([Presentation_Architecture §3](Presentation_Architecture.md#3-ui-pattern)) | Views stay dumb and replaceable |

---

## 3. Entity Composition

Entities are prefabs composed from small components, one concern each (composition over inheritance). There is no `Player` class, no `Entity` base class and no "god object" that other code reaches through.

```mermaid
flowchart TB
    subgraph PLAYER["PF_Character_Player (networked prefab, owner = player)"]
        direction TB
        NT["NetworkTransform<br/>owner authority"]
        MOVE["PlayerMovementController<br/>Movement"]
        INTER["PlayerInteractor<br/>Interaction"]
        CARRY["PlayerCarrier<br/>Interaction"]
        HP["Health : IDamageable<br/>Combat"]
        ATK["PlayerCombatController, IAttack<br/>Combat"]
        TRAV["IRealmTraveler adapter<br/>port from Core"]
        VIEWS["View components<br/>animation, VFX, audio"]
    end
    INTER -->|"adds and removes a movement lock"| MOVE
    INTER -. "subscribes to OnRollStarted" .-> MOVE
    ATK -->|"reads equipped weapon"| CARRY
    HP -->|"RollGate asks if the roll makes it invulnerable"| MOVE
    VIEWS -. subscribes .-> MOVE
    VIEWS -. subscribes .-> HP
    VIEWS -. subscribes .-> ATK
```

Composition rules:

- **Components find each other through serialized references on the prefab**, assigned in the Inspector and checked in `OnValidate`. No `GetComponent` in `Update`, no `SendMessage`, no `FindObjectOfType`, no lookup by tag or name.
- **References follow the module graph.** A Combat component may reference a Movement component on the same prefab; the reverse goes through an event or a Core interface ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)).
- **Capabilities are interfaces.** Code that hits something asks for `IDamageable`; code that uses something asks for `IInteractable`. It never asks "is this a mob".
- **Variation is prefab variants and data**, not subclasses: an elite mob is a variant with another `MobDefinition`.
- **Input is read only on the owner** (`isOwner`), authority code runs only on the host (`isServer`), views run everywhere. One prefab serves all three roles.

The same composition applies to mobs (`Health`, `MobBrain`, `NavMeshAgent`, views) and workstations (`Workstation`, two `ItemSocket`s, views).

---

## 4. Items Are Data

An item is a value, not an object. This is the Flyweight pattern: all shared data lives in the definition, and an item instance carries only what differs.

| Where the item is | Representation | Networked as |
| --- | --- | --- |
| In a backpack, socket, station or mailbox | An [`ItemValue`](../Core/_Core_Module.md#shared-types): category, definition ID, and up to two `ItemPart`s (a component has one, a weapon has two) | An element of the container's `SyncList` / `SyncVar` |
| In a player's hands, or lying in the world | One `WorldItem` networked object holding that same value | A spawned object with the value in a `SyncVar` |
| Its look | A visual instantiated locally from the definition | Not networked |

- `ItemValue` lives in Core so every module can carry an item without referencing Crafting; [`WeaponComponentData`](../Crafting/_Crafting_Module.md#unity-c-reference-code) is Crafting's typed view of an `ItemPart`.
- Moving an item between containers is a host-side move of a value; nothing spawns or despawns. Place and take are implemented once, in [`ItemSocket`](../Interaction/_Interaction_Module.md#unity-c-reference-code).
- An item becomes a networked object only when it needs a transform of its own in the world. Picking it up despawns the object and keeps the value.
- Item values are immutable. Processing produces a new value from an old one; it never edits in place, so a value that was replicated is never silently different on the host.
- Conservation is a host invariant: every transfer is "remove from A, add to B" in one synchronous handler, so a disconnect cannot duplicate or destroy an item.

---

## 5. State Machines

State machines are the main tool for time-dependent behaviour. The form is chosen by how much behaviour each state carries.

| Form | Use when | Examples |
| --- | --- | --- |
| `enum` + `switch` in one class | Few states, transitions are the whole behaviour | `DoorState`, station phases |
| **State pattern** (class per state) | States have substantial enter / update / exit logic and private data | Movement states, application flow |
| **Data-driven FSM** (shared states, behaviour selected by data) | Many entities share a graph but differ in parameters or strategy | Mobs by archetype; ritual phases (one director runs a phase list from `RitualDefinition`) |

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Locked
    Locked --> Ready: tier reached and purchased
    Ready --> EntryOpen: opened
    EntryOpen --> InProgress: entry window ends, someone inside
    EntryOpen --> Cooldown: entry window ends, nobody inside
    InProgress --> Cooldown: realm becomes empty
    Cooldown --> Ready: cooldown elapsed
```

The door machine above ([Door_Instances](../Exploration/Door_Instances.md)) shows the rules that apply to all of them:

1. **The host runs the machine.** Clients never transition on their own.
2. **Replicate the state ID and its start or deadline tick**, nothing else. Everything a client shows (timers, open animation, sealed surface) is derived from those two values, which also makes late join trivial.
3. **Transitions are functions of (state, event, tick)** and live in the domain, so the whole graph is unit-tested without a scene.
4. **Illegal transitions are rejected explicitly** (and asserted in development), not ignored by a missing `case`.
5. **One machine per concern.** A mob's AI state, its health and its animation state are three things; they are not folded into one enum.

Behaviour trees were considered for mobs and rejected for now ([Mob_AI](../Exploration/Mob_AI.md#architecture--implementation-approaches)); the FSM keeps host cost predictable.

---

## 6. Cross-Module Collaboration

The core loop crosses six modules. No module orchestrates the others; each reacts to events or calls downward, per [Module_Architecture §3](Module_Architecture.md#3-dependency-rules).

```mermaid
sequenceDiagram
    autonumber
    participant OR as Orders
    participant EX as Exploration
    participant IN as Interaction
    participant PC as Processing
    participant CR as Crafting
    participant PG as Progression

    OR->>PG: Read shop tier
    OR->>OR: Generate letter (obtainable materials are passed in)
    Note over OR,EX: Exploration reads required materials<br/>through IRequiredMaterialsSource (port)
    EX->>EX: Open door, populate realm with guarantees
    EX->>IN: Harvest and drops become carried item values
    IN->>PC: Item placed into a station
    PC->>CR: QualityRules, WeaponComponentData.Create
    PC->>IN: Component taken from station output
    IN->>CR: Components placed into bench sockets
    CR->>CR: WeaponAssembler builds AssembledWeapon
    IN->>OR: Weapon submitted to the outgoing tube
    OR->>CR: Read type, tier, element, materials
    OR->>PG: AddRewards(gold, reputation)
    PG->>PG: Tier upgrade available, save
```

Orders calls down into Progression for the shop tier and for rewards; `OnOrderCompleted` is raised afterwards as a notification for views. One input is still passed in by the caller: the materials obtainable through owned doors ([Module_Architecture §5](Module_Architecture.md#5-ports)).

Rules for collaboration:

1. **Downward: direct call** on an injected service, a same-scene reference or an anchor.
2. **Upward or sideways: event or port.** The lower module raises `OnX` or declares the interface; it never names the higher module.
3. **Events are raised by the owner of the state, after the state has changed**, on every peer, with the data subscribers need so they do not have to query back.
4. **Events are notifications, not requests.** A subscriber may not veto or alter the change. If the outcome depends on another module's answer, that is a port query made before the mutation.
5. **Subscribers are independent.** Correctness never depends on subscriber order.
6. **No global event channel.** To hear about an object you hold a reference to it or to the aggregate that owns it (a director, a manager, an anchor).

---

## 7. Inputs to Rules

Rules stay pure by receiving everything they would otherwise fetch.

| A rule needs | The shell provides | Never |
| --- | --- | --- |
| Current time | Host tick as a parameter; durations converted from seconds once | `Time.time`, `Time.deltaTime` |
| Randomness | A host-seeded `System.Random` stream | `UnityEngine.Random`, client rolls |
| Spatial facts (who is in range, what was hit) | Results of non-allocating physics queries run by the shell | `Physics.*` inside rules |
| Design values | The definition | Literals in code |
| Who acts | A plain player ID value | `PlayerID`, `NetworkIdentity` |

Timers are values, not components: a deadline tick stored in the model and compared on the tick. This costs nothing while waiting, survives being read by a late joiner, and needs no coroutine or `Invoke`.

---

## 8. Extension Recipes

What a typical content or feature addition touches. Anything larger than this table suggests is a sign the slice shape was broken somewhere.

| Addition | Data | Code | Other modules |
| --- | --- | --- | --- |
| New material, recipe, client archetype, shop tier | New asset, catalog rebuild | None | None |
| New mob of an existing archetype | `MobDefinition`, prefab variant, spawn table entry | None | None |
| New mob archetype | As above | One archetype strategy in Exploration | None |
| New resource node | `ResourceNodeDefinition`, prefab, spawn table entry | None | None |
| New realm | `RealmDefinition`, `DoorDefinition`, tables, one scene | None | None |
| New workstation | `StationDefinition`, step settings assets, `ProcessingRecipe` assets, prefab | None; one `IProcessStep` class if the work is of a new kind | UI only if it has an interface |
| New ritual phase | Entry in `RitualDefinition`, ritual step settings | None; one step class if no station has that work | None |
| New movement state | Settings fields | One state class ([recipe](../Movement/_Movement_Module.md#adding-a-new-move-eg-climbing)) | None |
| New weapon category | `WeaponTypeDefinition`, component materials, attack profile asset | None if an existing attack fits; otherwise one `AbstractAttackProfile` and `IAttack` pair in Combat | Orders reads it through existing fields |
| New commission criterion | — | One `CriterionKind` entry and its evaluator in Orders | None |
| New weapon stat | — | Crafting model, every reader | **GDD revision first** ([Crafting](../Crafting/_Crafting_Module.md#weapon-stat-model-locked)) |

---

## Testing Notes

- **EditMode, per mechanic:** rules as table-driven tests (inputs → expected result), state-machine transition tables including illegal transitions, item conservation for every transfer rule.
- **PlayMode, per mechanic:** the [Definition of Done](../../Development_Phases/Development_Roadmap.md#networking-first-principle) with host + client.
- **PlayMode, loop:** the Phase 1 success criterion (letter → gather → process → assemble → deliver) as one automated scenario on a host with one client.

---

## Open Technical Questions

- The item value is `ItemValue` in [Core](../Core/_Core_Module.md#shared-types). `WorldItem`, its networked-object form, is not specified yet and belongs to Interaction.
- Who supplies obtainable materials to `OrderManager.TryAddOrder` (§6): the proposed `IObtainableMaterialsSource` port.

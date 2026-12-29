---
id: Door_Instances
type: topic
module: Exploration
status: Draft
---

# Door Instances

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Door_Lifecycle](../../GDD/02_Systems/Exploration/M_Door_Lifecycle.md)

**Contents:** [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Counting Treatments](#counting-treatments) · [Baskets and Hatches](#baskets-and-hatches) · [Void Rooms](#void-rooms) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes)

---

## Technical Specifications

- **Rules:** The states and who may enter are in [M_Door_Lifecycle](../../GDD/02_Systems/Exploration/M_Door_Lifecycle.md#rules); buying a door is in [_Progression_Module](../Progression/_Progression_Module.md#technical-specifications).
- **Deadlines:** `EntryClosesAt` and `ReadyAt` are absolute host ticks. Clients compute countdowns from them; no "seconds remaining" value is sent.
- **Leaving:** The `ExitPortal` in the realm and the ejection after bleeding out both go through `DimensionalDoor`.
- **What a player loses:** a player who bleeds out drops the backpack into the realm's `SceneInventory` and keeps the weapon slots (`PlayerInventory.DropAll(withWeapons: false)`). A player who leaves the session drops both ([_Inventory_Module › Networking](../Inventory/_Inventory_Module.md#networking)).
- **Realm:** The door owns its `RealmInstance`, one at a time, and unloads it when the expedition ends.
- **Aether Drop-Chute:** Deposited units arrive in the workshop's receiving basket of the same door ([Baskets and Hatches](#baskets-and-hatches)).
- **Forecast:** a `DoorForecast` beside the door ([Horde › Forecast](Horde.md#forecast)).

---

## Architecture & Implementation Approaches

### Selected: Approach C — Pure expedition model with a thin door component

**Key statements**
- `ExpeditionModel` is a plain class that holds door state, members, players inside (by ID) and deadlines.
- A transition is a function of the model, an event (open requested, realm loaded, entered, left, player disconnected, tick) and the current tick.
- Entry permission is a single rule, `CanEnter`.
- A host-only loading flag rejects further open requests while the realm loads, so a door cannot load two realms. A failed load must be reported to the model as an event.
- A player leaving the session is treated as leaving the realm, so a disconnect cannot keep an expedition running.
- `DimensionalDoor` is the authority component: it guards intents, feeds events to the model, replicates the result, asks the realm service to load and unload, and requests teleports.

**Key decisions**
- Entry rules and realm lifetime need one owner.
- Door rules have the most edge cases in the module, so they must be unit-testable.
- Disconnects and repeated requests are normal in co-op and must not leave a door stuck.

### Rejected

- **Approach A — Host-side door state machine in the component:** its rules cannot be tested without a scene, a second open request loads a second realm, and a disconnected player stays inside forever.
- **Approach B — Realm-owned lifecycle:** it splits entry rules and realm lifetime across two objects and makes the door's state harder to show in the workshop.

---

## Networking

- Door state, `entryClosesAt` and the member list replicate on change as `SyncVar` / `SyncList` (members are shown on the sealed door surface).
- Entering and leaving are `[ServerRpc]` requests; the steps of entering are shown below. Leaving runs them in reverse and ends with `RemovePlayerFromScene`.
- The teleport is sent only after the host knows the client has loaded the scene; otherwise the character would arrive in an unloaded world. The owner moves itself because movement is client-authoritative ([_Movement_Module](../Movement/_Movement_Module.md)).
- Drop-chute deposits are host RPCs that move units out of the backpack. What arrives and is not a raw is a `WorldItem` in the hall's `SceneInventory`.

```mermaid
sequenceDiagram
    autonumber
    participant PC as Player (owner client)
    participant DH as DimensionalDoor on host
    participant SM as PurrNet ScenesModule
    participant CL as Client scene loading
    participant CH as Character on owner

    PC->>DH: ServerRpc RequestEnter
    DH->>DH: Guard: CanEnter (door state, membership, range)
    DH->>SM: AddPlayerToScene(player, realm scene)
    SM-->>CL: Load private scene
    CL->>CL: RealmScope built, realm objects spawn and inject
    SM-->>DH: Player loaded scene
    DH->>DH: Add member, set occupied
    DH-->>CH: TargetRpc Teleport(entry anchor)
    CH->>CH: Move self, clear interpolation, fade in
```

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `DoorDefinition` | entry window, cooldown | [Exploration › Doors](../../GDD/06_Balancing/Exploration.md#doors) |
| `DoorDefinition` | required tier, gold price, owned at start | [Progression › Doors](../../GDD/06_Balancing/Progression.md#doors) |

### Door Assets

| Asset | Location |
|---|---|
| `Door_VerdantCorruption` | [L01_Verdant_Corruption](../../GDD/04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |
| `Door_PyroclasticTrench` | [L02_Pyroclastic_Trench](../../GDD/04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) |
| `Door_AstralQuarry` | [L03_Astral_Quarry](../../GDD/04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) |
| `Door_FrostbiteCavern` | [L04_Frostbite_Cavern](../../GDD/04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) |

## Counting Treatments

Design: [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#rules), rule 13. The rule itself is `TreatmentRules.Enter` ([_Crafting_Module › Modifiers](../Crafting/_Crafting_Module.md#modifiers)).

- `ExpeditionCounter`, a host-side session service, gives each opened realm a number from 1 to 255 and saves the last one. `RealmState` carries it.
- `TreatmentWear`, a host-side service in `RealmScope`, calls `Enter` for the units in `PlayerInventory.WeaponSlots` when `RealmInstance.Admit` brings the player in, and again on `SlotGroup.OnSlotChanged` of that group while they are in the realm. The result goes back into the same slot with `Replace`. The number inside the mark makes repeated calls harmless.
- It runs before `PlayerCombat.EnterField`, so the attack is compiled without the treatments that have just ended.
- A weapon in the backpack is not counted.

## Baskets and Hatches

- **`ReceivingBasket`**, one beside each Magic Door, has a `StorageInventory` ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)) whose filter takes raws. For now it keeps them as numbers in a `WorkshopStorage` of its own (section `basket.<DoorId>` of the save, written by `BasketSave`); whether they become units is open ([_Inventory_Module › Open Technical Questions](../Inventory/_Inventory_Module.md#open-technical-questions)). The chute and the rigs of the door's realm add to it.
- **Taking from it:** a press takes one unit of what there is most of into the backpack, a hold fills the backpack in the same order.
- `BasketSave` asks for a save within 45 s and not within 5 s like other sections: a rig changes it every few seconds, and a save writes everything. The end of an expedition saves at once with the forecast. `SessionSave` reports two sections with the same key.
- Materials, components and weapons from the chute are not raws: they are dropped into the hall's `SceneInventory` where the basket stands, so each is a `WorldItem` in it.
- **`SupplyHatch`** of a void room takes raws and materials out of the backpack, whatever vessel they are in: a press one unit, a hold as many as there is room for. `StoreDirectory` offers each unit to the stores of the room ([_Interaction_Module › Stores](../Interaction/_Interaction_Module.md#stores)): first those that hold the same kind, then empty Raw Shelves for a raw. What finds no place is dropped into the `SceneInventory` of the void room, behind its door, not into that of the hall.
- **The way back** from a void room is through its door, in a backpack.

## Void Rooms

- Each void room has a `SceneInventory` of its own. `SceneInventoryDirectory` finds it by position, because a void room has no scope ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).
- Scene, window and travel are as built ([Prototype › How It Is Built](../../Development_Phases/Prototype_Void_Factory.md#how-it-is-built)). `VoidRoomDefinition` is an `IDoorOffer` with a `RequiredId`: the Spirit Stand for the first room, the room before for each other ([_Progression_Module › Gates](../Progression/_Progression_Module.md#gates)).
- The first room costs nothing, so it is owned the moment its research is done, and its door opens by itself.
- Four definitions and scenes, `VoidRoom_01` to `VoidRoom_04`, come from one method of the generator. A new room is an empty floor: exit, hatch and contract crate stand, everything else is built by the team ([_Automation_Module › Building](../Automation/_Automation_Module.md#building)).

---

## Unity C# Reference Code

**Status**
- `AetherDropChute` still takes a list of values and raises an event for each. In the design `InventoryTransfer` moves each unit out of the backpack, and the host puts it into the basket or the hall's `SceneInventory`.

### Expedition Model

```csharp
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Exploration
{
    public enum DoorState : byte { Locked, Ready, EntryOpen, InProgress, Cooldown }

    [CreateAssetMenu(menuName = "Armotheca/Exploration/Door Definition")]
    public class DoorDefinition : ScriptableObject, IDoorOffer
    {
        [field: SerializeField] public string DoorId { get; private set; }             // "PyroclasticTrench"
        [field: SerializeField] public RealmDefinition Realm { get; private set; }

        // Progression › Doors
        [field: SerializeField, Min(0)] public int RequiredTier { get; private set; } = 1;   // must be open for research
        [field: SerializeField] public string RequiredId { get; private set; }               // empty for the four realm doors
        [field: SerializeField, Min(0)] public int GoldPrice { get; private set; }
        [field: SerializeField] public bool OwnedAtStart { get; private set; }

        // Exploration › Doors
        [field: SerializeField] public float EntryWindowSeconds { get; private set; }
        [field: SerializeField] public float CooldownSeconds { get; private set; }
    }

    /// <summary>
    /// All door rules: state, membership, who is inside, deadlines. Plain C#; every method is a transition
    /// for one event at a given host tick. The door component only feeds it events and acts on what it returns.
    /// </summary>
    public sealed class ExpeditionModel
    {
        private readonly uint _entryWindowTicks;
        private readonly uint _cooldownTicks;
        private readonly HashSet<ulong> _members = new();
        private readonly HashSet<ulong> _inside = new();

        public ExpeditionModel(uint entryWindowTicks, uint cooldownTicks, bool owned)
        {
            _entryWindowTicks = entryWindowTicks;
            _cooldownTicks = cooldownTicks;
            State = owned ? DoorState.Ready : DoorState.Locked;
        }

        public DoorState State { get; private set; }
        public bool IsLoading { get; private set; }          // host-only; the realm is being loaded
        public uint EntryClosesAt { get; private set; }      // absolute host ticks, replicated
        public uint ReadyAt { get; private set; }
        public IReadOnlyCollection<ulong> Members => _members;
        public bool IsOccupied => _inside.Count > 0;

        /// <summary>The door was purchased.</summary>
        public void Unlock()
        {
            if (State == DoorState.Locked) State = DoorState.Ready;
        }

        /// <summary>Returns true if the caller must start loading the realm. A second request while loading is refused.</summary>
        public bool RequestOpen()
        {
            if (State != DoorState.Ready || IsLoading) return false;
            IsLoading = true;
            return true;
        }

        public void RealmLoaded(uint tick)
        {
            IsLoading = false;
            _members.Clear();
            EntryClosesAt = tick + _entryWindowTicks;
            State = DoorState.EntryOpen;
        }

        public void RealmLoadFailed() => IsLoading = false;   // the door stays Ready

        /// <summary>The single entry rule.</summary>
        public bool CanEnter(ulong playerId) =>
            State == DoorState.EntryOpen || (State == DoorState.InProgress && _members.Contains(playerId));

        public bool Enter(ulong playerId)
        {
            if (!CanEnter(playerId)) return false;
            _inside.Add(playerId);
            _members.Add(playerId);
            return true;
        }

        /// <summary>
        /// Exit portal, ejection or disconnect. Returns true if the expedition ended and the realm must be unloaded.
        /// </summary>
        public bool Leave(ulong playerId, uint tick)
        {
            if (!_inside.Remove(playerId)) return false;
            return _inside.Count == 0 && State == DoorState.InProgress && End(tick);
        }

        /// <summary>Evaluates deadlines. Returns true if the expedition ended and the realm must be unloaded.</summary>
        public bool Tick(uint tick)
        {
            switch (State)
            {
                case DoorState.EntryOpen when tick >= EntryClosesAt:
                    State = DoorState.InProgress;
                    return _inside.Count == 0 && End(tick);   // nobody went in

                case DoorState.Cooldown when tick >= ReadyAt:
                    State = DoorState.Ready;
                    return false;

                default:
                    return false;
            }
        }

        private bool End(uint tick)
        {
            _members.Clear();
            ReadyAt = tick + _cooldownTicks;
            State = DoorState.Cooldown;
            return true;
        }
    }
}
```

### Door, Portal and Chute

```csharp
using System;
using System.Collections.Generic;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Progression;

namespace Armotheca.Exploration
{
    /// <summary>
    /// Host authority of one door: guards intents, feeds the model, replicates State / EntryClosesAt / Members,
    /// loads and unloads its realm and requests teleports.
    /// </summary>
    public class DimensionalDoor : MonoBehaviour, IPlayerBound
    {
        [SerializeField] private DoorDefinition _definition;
        [SerializeField] private Transform _workshopAnchor;
        [SerializeField] private ShopProgressionManager _progression;   // same scene, lower layer

        [Inject] private IHostClock _clock;
        [Inject] private RealmInstanceService _realmService;
        [Inject] private PlayerBindings _playerBindings;

        private readonly Dictionary<ulong, IRealmTraveler> _travelers = new();   // players currently in the realm
        private ExpeditionModel _model;
        private RealmInstance _instance;
        private DoorState _lastState;
        private int _lastMemberCount;

        public DoorDefinition Definition => _definition;
        public DoorState State => _model.State;
        public uint EntryClosesAt => _model.EntryClosesAt;
        public IReadOnlyCollection<ulong> Members => _model.Members;

        public event Action<DoorState> OnStateChanged;
        public event Action<IReadOnlyCollection<ulong>> OnMembersChanged;

        private void Start()   // injected fields are not ready in Awake
        {
            _model = new ExpeditionModel(_clock.ToTicks(_definition.EntryWindowSeconds), _clock.ToTicks(_definition.CooldownSeconds),
                                        _progression.IsDoorOwned(_definition.DoorId));
            _lastState = _model.State;
            _progression.OnDoorPurchased += HandleDoorPurchased;
            _playerBindings.Register(this);
        }

        private void OnDestroy()
        {
            _progression.OnDoorPurchased -= HandleDoorPurchased;
            _playerBindings.Unregister(this);
        }

        private void HandleDoorPurchased(string doorId)
        {
            if (doorId != _definition.DoorId) return;
            _model.Unlock();
            Publish();
        }

        // ---------- Opening ----------

        public void Open() => OpenAsync(destroyCancellationToken).Forget();

        private async UniTaskVoid OpenAsync(CancellationToken cancellation)
        {
            if (!_model.RequestOpen()) return;   // not Ready, or already loading
            try
            {
                _instance = await _realmService.LoadAsync(_definition.Realm, cancellation);
                _instance.ExitPortal.OnUsed += Exit;
                _model.RealmLoaded(_clock.Tick);
            }
            catch (Exception) when (!cancellation.IsCancellationRequested)
            {
                _model.RealmLoadFailed();
                throw;
            }
            Publish();
        }

        public void HostTick(uint tick)
        {
            if (_model.Tick(tick)) UnloadRealm();
            Publish();
        }

        // ---------- Entering / leaving ----------

        public bool Enter(IRealmTraveler traveler)
        {
            if (!_model.Enter(traveler.PlayerId)) return false;

            _travelers[traveler.PlayerId] = traveler;
            _instance.SetOccupied(true);
            // Production: add the player to the private scene first, teleport once the client has loaded it.
            traveler.TeleportTo(_instance.EntryAnchor.position, _instance.EntryAnchor.rotation);
            Publish();
            return true;
        }

        /// <summary>Exit Portal, or stepping back through the door from the realm side.</summary>
        public void Exit(IRealmTraveler traveler)
        {
            if (!_travelers.Remove(traveler.PlayerId)) return;
            traveler.TeleportTo(_workshopAnchor.position, _workshopAnchor.rotation);
            Left(traveler.PlayerId);
        }

        /// <summary>Downed bleed-out (see Combat): cargo stays in the realm, the player can re-enter as a member.</summary>
        public void Eject(IRealmTraveler traveler, Action dropBackpack)
        {
            dropBackpack();   // PlayerInventory.DropAll(withWeapons: false), supplied by the caller
            Exit(traveler);
        }

        /// <summary>The player left the session while inside. Called through PlayerBindings (the door's lease on its members).</summary>
        public void ReleasePlayer(ulong playerId)
        {
            if (_travelers.Remove(playerId)) Left(playerId);
        }

        private void Left(ulong playerId)
        {
            bool ended = _model.Leave(playerId, _clock.Tick);
            if (_instance != null && !_model.IsOccupied) _instance.SetOccupied(false);   // Realm Pressure pauses while empty
            if (ended) UnloadRealm();
            Publish();
        }

        private void UnloadRealm()
        {
            if (_instance == null) return;
            _instance.ExitPortal.OnUsed -= Exit;
            _realmService.Unload(_instance);
            _instance = null;
            _travelers.Clear();
        }

        /// <summary>Raises events for what changed. In production the same values are written to SyncVars here.</summary>
        private void Publish()
        {
            if (_model.Members.Count != _lastMemberCount)
            {
                _lastMemberCount = _model.Members.Count;
                OnMembersChanged?.Invoke(_model.Members);
            }
            if (_model.State == _lastState) return;
            _lastState = _model.State;
            OnStateChanged?.Invoke(_lastState);
        }
    }

    /// <summary>Always-open portal in every realm's Entry area. Used via an instant interaction.</summary>
    public class ExitPortal : MonoBehaviour
    {
        public event Action<IRealmTraveler> OnUsed;

        public void Use(IRealmTraveler traveler) => OnUsed?.Invoke(traveler);
    }

    /// <summary>Realm-side chute that ships deposited items to the workshop basket.</summary>
    public class AetherDropChute : MonoBehaviour
    {
        public event Action<ItemValue> OnItemShipped; // the workshop's basket listens

        public void Deposit(IReadOnlyList<ItemValue> items)
        {
            for (int i = 0; i < items.Count; i++) OnItemShipped?.Invoke(items[i]);
        }
    }
}
```

---

## Testing Notes

- **A second opening of the same realm** in one session has to be tried after every change of `RealmScope`: a circle of dependencies between two services shows only then, because the container knows their types from the first time on. One between `HitResolver` and `HitDisplay` kept every second expedition from opening until 2026-12-28; `ContainerTests` looks for it now.
- Door stays `Locked` while its tier is not open even with enough gold; purchase moves it to `Ready` and persists.
- A non-member is refused after the entry window; a member who used the Exit Portal can re-enter while a teammate is inside.
- Last player leaving during `InProgress` unloads the realm and starts cooldown; leaving during `EntryOpen` does not.
- Entry window closing with nobody inside ends the expedition immediately.

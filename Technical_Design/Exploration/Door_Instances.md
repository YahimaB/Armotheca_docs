---
id: Door_Instances
type: topic
module: Exploration
status: Draft
---

# Door Instances

> **Module:** [_Exploration_Module](_Exploration_Module.md) · **Design:** [M_Door_Lifecycle](../../GDD/02_Systems/Exploration/M_Door_Lifecycle.md) · **Related:** [Realm_Loading](Realm_Loading.md) · [_Progression_Module](../Progression/_Progression_Module.md)

---

## Technical Specifications

- **Door data:** `DoorDefinition` (SO): door ID, destination `RealmDefinition`, required shop tier, gold price, owned-at-start flag.
- **Ownership:** Stored in `ProgressionSaveData.OwnedDoorIds` and persisted with progression. Purchases go through `ShopProgressionManager.PurchaseDoor` (see [Shop Progression](../Progression/_Progression_Module.md)).
- **States:** `Locked → Ready → EntryOpen → InProgress → Cooldown → Ready`.
  - `Locked`: tier not reached or not purchased (the door shows its price plaque once the tier is reached).
  - `EntryOpen` (entry window: [Exploration › Doors](../../GDD/06_Balancing/Exploration.md#doors)): anyone may enter; every entrant is added to the expedition's member set.
  - `InProgress`: only members may enter. The expedition ends when the realm becomes empty.
  - If the entry window closes with nobody inside, the expedition ends immediately.
  - `Cooldown` (same table) after the expedition ends.
- **No timer inside realms.** Door timestamps (`entryClosesAt`, `readyAt`) are host-authoritative and replicated as absolute server times; clients compute countdowns locally.
- **Leaving:** Realm-side `ExitPortal` (always open) and the downed bleed-out ejection both call `DimensionalDoor.Exit` / `Eject`.
- **Realm lifetime:** The door owns its `RealmInstance` and unloads it when the expedition ends. One realm per door at a time.
- **Aether Drop-Chute:** Realm interactable that converts deposited items into spawns at the workshop receiving basket for the same door.
- **Performance:** Up to 4 concurrent realms (one per owned door) within memory budget (target ≤ 150 MB per loaded realm).

---

## Architecture & Implementation Approaches

### Approach A: Host-side Door State Machine with Membership Set

**Key statements**
- `DimensionalDoor` evaluates timestamps in `Update` on the host.
- It tracks `members` (player IDs) and `inside` (travelers currently in the realm).
- Entry permission is a single rule: `EntryOpen || (InProgress && members.Contains(player))`.
- The door owns its `RealmInstance` and unloads it when the expedition ends.

**Pros**
- All door rules live in one place.
- Trivially serializable.
- No coroutine lifetime issues.

**Cons**
- The component is also realm owner, teleport coordinator and progression listener, so its rules cannot be tested without a scene.
- Nothing guards the door while the realm loads, so a second open request starts a second realm.
- A player who disconnects inside the realm stays in `inside`, so the expedition cannot end.
- Entry window and cooldown are fields on the component although the Data table assigns them to `DoorDefinition`.

### Approach B: Realm-owned Lifecycle

**Key statements**
- The realm instance decides when it ends; the door just forwards players.

**Pros**
- Realm clean-up logic sits with the realm.

**Cons**
- Entry rules and realm lifetime get split across two objects.
- Harder to show door state in the workshop UI.

### Approach C: Pure Expedition Model with a Thin Door Component

**Key statements**
- `ExpeditionModel` is a plain class holding door state, members, players inside (by ID) and deadlines as host ticks.
- A transition is a function of the model, an event (open requested, realm loaded, entered, left, player disconnected, tick) and the current tick.
- A host-only loading flag rejects further open requests while the realm loads; the player-facing states stay those of Technical Specifications.
- A player leaving the session is treated as leaving the realm.
- Entry permission remains the single rule of Approach A.
- `DimensionalDoor` is the authority component: it guards intents, feeds events to the model, replicates state, deadline and members, asks the realm service to load and unload, and requests teleports.
- Entry window and cooldown come from `DoorDefinition`.

**Pros**
- Every rule and edge case is an EditMode test.
- A disconnect cannot leave an expedition running forever.
- A realm cannot be loaded twice for one door.
- Late join needs only the state and its deadline tick.

**Cons**
- One more class and an event type.
- Model and component must be changed together when a rule changes.
- Loading failures reach the model only if the component reports them as events.

### Selected: Approach C

**Key decisions**
- One owner for entry rules and realm lifetime (the strength of Approach A) is kept; Approach B splits them.
- Door rules have the most edge cases in the module, so they must be unit-testable.
- Disconnects and repeated requests are normal in co-op and must not leave a door stuck.
- Deadlines must be host ticks, replicated as absolute values.

---

## Networking

- Door state, `entryClosesAt` and the member list replicate on change as `SyncVar` / `SyncList` (members are shown on the sealed door surface).
- Entering and leaving are `[ServerRpc]` requests; the steps of entering are shown below. Leaving runs them in reverse and ends with `RemovePlayerFromScene`.
- The teleport is sent only after the host knows the client has loaded the scene; otherwise the character would arrive in an unloaded world. The owner moves itself because movement is client-authoritative ([Movement](../Movement/_Movement_Module.md)).
- Door purchase is a host RPC from the price plaque's hold interaction; the host validates tier and gold.
- Drop-chute deposits are host RPCs; spawned workshop items are host-spawned network objects.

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

---

## Unity C# Reference Code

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
        [field: SerializeField, Min(1)] public int RequiredTier { get; private set; } = 1;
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
        public void Eject(IRealmTraveler traveler, Action dropCarriedCargo)
        {
            dropCarriedCargo();   // backpack + hands, supplied by the caller from the player's carrier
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
        public event Action<ItemValue> OnItemShipped; // workshop basket listens and spawns the item

        public void Deposit(IReadOnlyList<ItemValue> items)
        {
            for (int i = 0; i < items.Count; i++) OnItemShipped?.Invoke(items[i]);
        }
    }
}
```

- The build has no `IRealmTraveler`: Exploration already references Combat and Movement, so doors and portals pass the `PlayerVitals` of the player.
- Clients compute the entry countdown from the replicated `EntryClosesAt` tick; no "seconds remaining" value is sent.

---

## Testing Notes

- Door stays `Locked` below the required tier even with enough gold; purchase moves it to `Ready` and persists.
- A non-member is refused after the entry window; a member who used the Exit Portal can re-enter while a teammate is inside.
- Last player leaving during `InProgress` unloads the realm and starts cooldown; leaving during `EntryOpen` does not.
- Entry window closing with nobody inside ends the expedition immediately.

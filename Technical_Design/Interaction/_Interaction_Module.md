---
id: _Interaction_Module
type: module
module: Interaction
namespace: Armotheca.Interaction
status: Draft
---

# Interaction Module

> **Design:** [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Vessels](#vessels) · [The Material Clock](#the-material-clock) · [Stores](#stores) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Material_Storage › Stores](../../GDD/02_Systems/Processing/M_Material_Storage.md#stores) | [Stores](#stores) |
| [M_Instant_Interaction](../../GDD/02_Systems/Interaction/M_Instant_Interaction.md) | [Architecture](#architecture--implementation-approaches) — `IInstantInteractable`, `InventoryPress` |
| [M_Continuous_Interaction](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md) | [Architecture](#architecture--implementation-approaches) — `IContinuousInteractable`; [Networking](#networking); sweeping up a pile: [Vessels](#vessels) |
| [M_Targeting](../../GDD/02_Systems/Interaction/M_Targeting.md) | [Technical Specifications](#technical-specifications) — `PlayerInteractor` targeting; [Architecture](#architecture--implementation-approaches) — the three inputs |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | `InteractionPrompt` here; view in [_UI_Module](../UI/_UI_Module.md) |

Where items are held is the Inventory module's ([_Inventory_Module](../Inventory/_Inventory_Module.md)); this module turns a player's input into its calls.

---

## Technical Specifications

- **Contracts:** One object may offer options for all three inputs at once (a station: a press takes its product or loads a unit, a hold works it, the options button chooses its work).
- **Targeting:** Candidates come from a sphere in front of the player on an `Interactable` layer, scored by distance and facing angle. Runs at 10 Hz on the local client for prompts; validated by the host on use.
- **Performance budget:** Targeting query < 0.02 ms per local player; no per-frame allocations.
- **Dependencies:** `Armotheca.Interaction` references Core, Inventory and Movement. Inventory knows nothing of targets, prompts or buttons.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Contracts with options, a context interface and shared building blocks

**Key statements**

The three inputs ([M_Targeting › The Three Inputs](../../GDD/02_Systems/Interaction/M_Targeting.md#the-three-inputs)):
- `PlayerInteractor` finds the best target, shows its options and forwards one of the three inputs to it. Workstations, nodes, doors, stores, loose items and downed players all use this flow.
- A press moves one unit between the target and the backpack, and it takes before it gives. At a target that holds no items it is the target's one use.
- A hold does the target's own job. Which job that is never depends on what the backpack holds.
- The options button does everything else the target can do.
- An option of the options button is offered only while it can be done, so it never carries a blocked reason.
- With one such option the button does it. With several, the button opens them as a short list at the prompt, and the player chooses one.
- The list is local to the player who opened it. The host hears only of the option that was chosen.
- An option of the options button that takes time is held, and runs as a hold does, on `IContinuousInteractable`.

The contracts:
- `IInteractable.GetOptions` fills a caller-provided buffer with what the object offers this player now, so prompt and host validation read the same list and cannot disagree.
- `IInstantInteractable` executes an option at once; `IContinuousInteractable` begins, ticks and ends one that takes time.
- Contracts receive an `IInteractor` context, so they can be tested with a fake.
- `IInteractor` is what an interactable needs from the player: the player's ID, and the `Backpack` as a `SlotGroup` to read when it works out its options.
- An interactable never changes a slot through `IInteractor`. Taking and giving go through `PlayerInventory` and `InventoryTransfer` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)).
- `PlayerInteractor` implements `IInteractor`, because `PlayerInventory` lies in a module below this one.

The shared building blocks:
- `InventoryPress` works out the press of every target that holds items. It offers take and give at the slot groups its owner names: the one to take from and those to give to. For a store and a socket they are one and the same.
- Where one group serves two targets, as the output slots serve a station and its leftover tray, the owner also names which of the slots belong to the target.
- `InventoryPress` offers "take" when there is a unit to take and the backpack has room for it. Otherwise it offers "give", for the first unit in the backpack that one of the target's slot groups takes.
- The output and the inputs of a station, the assembly bench, the chute, the mailbox, stores and racks compose `InventoryPress`. What fits is decided by the filter of the slot group, never by the interactable.
- A helper that a player sets on a station goes into no slot group. The station takes it out of the backpack itself ([_Processing_Module › Inventories of a Station](../Processing/_Processing_Module.md#inventories-of-a-station)).
- Where being filled is the target's own job, its hold ends with `InventoryTransfer.TryMoveFirstAccepted` from the backpack, repeated on the host until nothing more moves.
- Helper counting, progress and retention are a plain `HoldProgress`, used by composition.

Rules for all of them:
- Option IDs travel in RPCs and must stay stable per object type.
- The option list is rebuilt at the targeting rate and must stay allocation-free.
- Blocked reasons are codes; the UI turns them into text.

**Key decisions**
- A player must never have to guess what a button does, so the trigger says which kind of thing happens and the backpack only says which unit moves.
- Stations need more than one action besides their own job (choose a work, take a helper off), and those must not compete with a press or a hold.
- Take and give is the most repeated interaction in the game and must be implemented once.
- Interactables must be testable without a player prefab.
- Station-specific logic stays in code.
- The contract names of the first version are kept so other modules and docs stay stable.

### Rejected

- **Approach A — Interface contracts and a central interactor:** an object can offer only one press and one hold action, and take, give and helper logic is rewritten in every station.
- **Approach B — Data-driven interaction table:** it cannot express station-specific logic, grows with items × targets, and the actions still need code.

---

## Networking

- **One way in:** `RequestPress` and `RequestHold` carry the target and the option ID; `RequestStopHold` ends the hold. An option of the options button uses the same two: the option ID tells it apart.
- **A press that moves a unit** is such an option. Its ID says whether the prompt showed "take" or "give", so a press that comes too late to take never gives instead. After its checks the host calls `PlayerInventory.Take` or `PlayerInventory.Give`, which are host methods, not RPCs.
- The **host** checks the option again (distance, line of sight, busy state) and executes it. Which unit moves, and whether it may, is decided by the host in `InventoryTransfer`.
- When two players reach for the same unit, the first request the host processes wins; the other player gets a reason ([_Inventory_Module › Networking](../Inventory/_Inventory_Module.md#networking)).
- This module replicates nothing of what a player has: backpack and weapon slots are the slot groups of `PlayerInventory`, which replicates them itself.
- Continuous progress is **ticked on the host** and replicated as a normalized value (≤ 10 Hz) for progress bars, which read `Progress01` of the current target. Clients predict the bar locally and correct on update.
- Busy/exclusive locks (one player per anvil) live on the host to prevent double use.
- **A player who leaves** is taken out of the helpers of the hold. What that player had is dropped by the Inventory module.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| Owners of a `HoldProgress` | `ProgressRetentionSeconds`, helper bonus; duration of the hold that fills a target from the backpack; every other duration and max helpers come from the sheet of the owner's system | [Interaction › Continuous Interaction](../../GDD/06_Balancing/Interaction.md#continuous-interaction) |
| `StoreDefinition` (five assets) | the `SlotGroupDefinition` of the storage slots: slot count, item filter, clock policy | [Processing › Storage](../../GDD/06_Balancing/Processing.md#storage); filter and clocks: [M_Material_Storage › What a Store Holds](../../GDD/02_Systems/Processing/M_Material_Storage.md#what-a-store-holds) |
| `MaterialSettings` (a Core type), read here | what sweeping up a pile and the push of a burst need | [_Inventory_Module › Data](../Inventory/_Inventory_Module.md#data) |
| `PlayerInteractor` | reach | [Interaction › Targeting](../../GDD/06_Balancing/Interaction.md#targeting) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnContinuousStateChanged` | A held option starts / stops | Movement (`SetLock`), animation |
| `OnPromptChanged` | The target or its options change | Interaction prompt |
| `BurstService.OnBurst` (every peer) | A unit burst | VFX, audio, camera |

What happens to units is told by the events of the Inventory module ([_Inventory_Module › Events](../Inventory/_Inventory_Module.md#events)): `SlotGroup.OnSlotChanged` for a changed slot, `InventoryTransfer.OnRefused` for the reason on the prompt, `InventoryClock.OnSettled` for a clock that ended. This module listens to one of them, `InventoryClock.OnBurst`.

---

## Vessels

Which material container a unit is in follows from its material state and from where it is, and is never stored ([_Inventory_Module › Items and Units](../Inventory/_Inventory_Module.md#items-and-units)). Interaction does three things around them: it triggers the spill, offers the sweep and pushes on a burst.

- **Spilling:** `PowderCarrier`, a small owner-side component on the player prefab, asks every frame whether the backpack holds a powder while the player sprints, jumps or rolls, and then calls `PlayerInventory.SpillPowder` once. Which units fall, and where, is decided by the Inventory module on the host.
- **Why the owner triggers it:** sprinting is owner knowledge (`PlayerMovementController`), so the host does not guess it from the speed.
- **Sweeping up:** a pile is a `WorldItem` whose unit is a powder. It offers no press. Its hold, "sweep up", has a `HoldProgress`, and when that completes the unit goes into the backpack through `PlayerInventory.Take`. With a full backpack the hold is blocked.
- **Every other `WorldItem`** is picked up with a press, through `PlayerInventory.Take`.
- **A drop of a node or a mob** needs no press: `LootCollector` takes a `WorldItem` that is marked `AutoCollect` when the player walks over it ([_Inventory_Module › The Scene Inventory](../Inventory/_Inventory_Module.md#the-scene-inventory)).
- **The push of a burst:** `BurstService` (session, networked object in the scene) listens to `InventoryClock.OnBurst` on the host. The host moves every `WorldItem` within the radius outwards and tells all peers.
- **Each peer pushes its own player** with `PlayerMovementController.Push(velocity)`, which adds a decaying velocity, because movement is owner-authoritative ([_Movement_Module › Pushes](../Movement/_Movement_Module.md#pushes)).
- **Interaction does not decide what bursts.** A clock that ran out, a drop and a spill reach `BurstService` in the same way.

---

## The Material Clock

The clocks of all units are ended by `InventoryClock`, a host service of the Inventory module ([_Inventory_Module › Conditions and Clocks](../Inventory/_Inventory_Module.md#conditions-and-clocks)). Interaction ends no clock and starts none.

- **What is left to do here** is the push when a settled unit bursts: `BurstService` ([Vessels](#vessels)).
- **A unit that settles while a player targets it** needs no message of its own: the options are rebuilt at the targeting rate, and the host checks them again on use.

---

## Stores

A store is a prop that owns a `StorageInventory` with one slot group, `StorageSlots` ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). Players use it through `InventoryPress`; imps and links use it as an `IItemStop` ([_Automation_Module › Stops](../Automation/_Automation_Module.md#stops)).

- **`MaterialStore`** is the component on the prop. It owns the inventory, the interactable and the stop, and it moves no unit itself.
- **`StoreDefinition`** is the kind of store that the station catalog lists. It names the `SlotGroupDefinition` of the storage slots and repeats nothing of it.
- **The filter** takes the states of the store and keeps to the material put in first (`KeepToFirst`). An empty store takes anything of its states again.
- **The same material** means the same substance and stock in the same form; conditions do not count. A unit that fades inside stays and is handed out like the others. Whoever wants only hot ingots finds them with `TryFindFor`.
- **The clock policy** holds up what the store holds up: setting in a Lidded Pot, nothing in the others. `InventoryTransfer` clears the clock on the way in and starts it anew on the way out.
- **A press takes** the unit whose clock ends first. It gives one only where there is nothing to take, or with a full backpack.
- **A hold fills the store** from the backpack: being filled is its own job.
- **View:** at most twelve units are drawn; the label names the kind and the number.

| Asset | Filter takes | Clock policy |
| --- | --- | --- |
| `Store_RawShelf` | Raws, by their item IDs | `RunAll` |
| `Store_Rack` | Solid, lumps and frozen blocks too; Vapour in its Jar | `RunAll` |
| `Store_LiddedPot` | Paste | `HoldSetting` |
| `Store_Bin` | Powder | `RunAll` |
| `Store_Tank` | Liquid, Essence | `RunAll` |

**Shelves of the hall**
- `WorkshopStorage` is a `StorageInventory` for the hall's raws, and its filter takes raws and nothing else. Unlike a store it does not keep to one material.
- `StorageShelf` is the interactable in front of it: a press takes or gives one unit, a hold empties the raws of the backpack into it.
- What is built is paid from it.
- Whether it holds its raws as units or as numbers is open ([_Inventory_Module › Open Technical Questions](../Inventory/_Inventory_Module.md#open-technical-questions)).

**`StoreDirectory`**, a session service, lists the stores that have spawned on the host. The supply hatch ([Door_Instances › Baskets and Hatches](../Exploration/Door_Instances.md#baskets-and-hatches)) asks it for a store in the scene of the room, so Exploration does not need to know Automation.

**`LinkDefinition`** is declared beside `StoreDefinition`, because the station catalog lists both and lies below Automation:

```csharp
namespace Armotheca.Interaction
{
    public enum LinkKind : byte { Channel, Hopper, Pipe }

    [CreateAssetMenu(menuName = "Armotheca/Interaction/Link")]
    public class LinkDefinition : ScriptableObject
    {
        [field: SerializeField] public LinkKind Kind { get; private set; }
        [field: SerializeField] public MatterState State { get; private set; }
        [field: SerializeField] public float SecondsPerUnit { get; private set; }
        [field: SerializeField] public float MetresPerSecond { get; private set; }   // 0: arrives at once, across a shared edge
        public bool IsPipe => MetresPerSecond > 0f;
    }
}
```

---

## Unity C# Reference Code

**Status**

The code below still shows the build's shape. What the design has instead:
- `InteractionTrigger` has only `Press` and `Hold`; the design has a third trigger for the options button, and an option of it says whether it is held.
- `InteractionPrompt` has one press and one hold option; the design adds the options of the third trigger, one or a list.
- `BlockedReason.HandsFull` and `HandsEmpty`: a full backpack, and nothing in the backpack that the target takes.
- `IInteractor` with `Hands`, `HandsFree`, `TryTakeIntoHands`, `ReleaseHands` and `TryAddToBackpack`: the player's ID and the `Backpack` as a `SlotGroup` to read, implemented by `PlayerInteractor`.
- `ItemSocket` and `ItemTray`: slot groups of the owner's inventory, each with a `SlotGroupDefinition`, and `InventoryPress` for take and give. `SetFilter` becomes the owner's own `IItemFilter`.
- `ItemTray.StopClocks`: Processing clears the clocks of the units a job takes.
- `IMaterialHolder` and `MaterialClock`: `SlotGroup` and `InventoryClock` in the Inventory module. `MaterialRules`, which the clock calls, moves there from Core.
- `MaterialClock` calls `BurstService` itself; in the design `BurstService` listens to `InventoryClock.OnBurst`.
- `PlayerCarrier` with hands, a drawn slot and lists of its own: `PlayerInventory` in the Inventory module with two slot groups, `WeaponSlots` and `Backpack`. Nothing is drawn, and nothing is refused for its state.
- `PlayerCarrier.OnCarryChanged`: `SlotGroup.OnSlotChanged`.
- `PlayerInteractor` requires a `PlayerCarrier` and passes it on as the context: it is the context itself, and it sends a press that moves a unit through `PlayerInventory`.
- `PlayerInteractor.RefreshTarget` keeps the first press and the first hold option: it also collects every option of the third trigger.
- `InventoryPress` is not written.

### Contracts

```csharp
using System;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    public enum InteractionTrigger : byte { Press, Hold }

    /// <summary>Why an option cannot be used right now. The UI maps codes to text.</summary>
    public enum BlockedReason : byte
    {
        None,
        HandsFull,
        HandsEmpty,
        WrongItem,
        Occupied,     // socket already holds something
        Busy,         // another player holds the exclusive lock, or all helper slots are taken
        NotReady      // the object is not in a state that allows this action
    }

    /// <summary>One action an object offers a player right now.</summary>
    public readonly struct InteractionOption
    {
        public readonly byte Id;                   // stable per object type; sent in the intent RPC
        public readonly InteractionTrigger Trigger;
        public readonly string VerbKey;            // text key: "verb.place", "verb.pump"
        public readonly BlockedReason Blocked;

        public InteractionOption(byte id, InteractionTrigger trigger, string verbKey, BlockedReason blocked = BlockedReason.None)
        {
            Id = id;
            Trigger = trigger;
            VerbKey = verbKey;
            Blocked = blocked;
        }

        public bool IsAvailable => Blocked == BlockedReason.None;
    }

    /// <summary>What the prompt UI shows for the current target: its name and at most one press and one hold option.</summary>
    public readonly struct InteractionPrompt
    {
        public readonly string TargetNameKey;
        public readonly InteractionOption? Press;
        public readonly InteractionOption? Hold;

        public InteractionPrompt(string targetNameKey, InteractionOption? press, InteractionOption? hold)
        {
            TargetNameKey = targetNameKey;
            Press = press;
            Hold = hold;
        }
    }

    /// <summary>The acting player, as interactables see it. Implemented by PlayerCarrier; faked in tests.</summary>
    public interface IInteractor
    {
        ulong PlayerId { get; }
        ItemValue Hands { get; }
        bool HandsFree { get; }   // nothing in the hands, or a drawn weapon
        bool TryTakeIntoHands(in ItemValue item);
        ItemValue ReleaseHands();
        bool TryAddToBackpack(in ItemValue item);
    }

    /// <summary>Anything that can be targeted by the interactor.</summary>
    public interface IInteractable
    {
        Transform Transform { get; }
        string NameKey { get; }

        /// <summary>Writes the options offered to this player, most important first. Returns their count. No allocation.</summary>
        int GetOptions(IInteractor interactor, InteractionOption[] buffer);
    }

    /// <summary>Executes press options.</summary>
    public interface IInstantInteractable : IInteractable
    {
        bool Interact(byte optionId, IInteractor interactor);
    }

    /// <summary>Executes hold options. The object advances its own progress on the host tick.</summary>
    public interface IContinuousInteractable : IInteractable
    {
        float Progress01 { get; }
        bool Begin(byte optionId, IInteractor interactor);
        void End(IInteractor interactor);
        bool IsHeldBy(ulong playerId);   // false once the hold completed or was ended
    }
}
```

### Shared Building Blocks

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    /// <summary>
    /// Helpers, progress and retention of one hold action. Plain C#; owned by the object that offers the hold.
    /// Advanced once per host tick by its owner, however many helpers there are.
    /// </summary>
    public sealed class HoldProgress
    {
        private readonly float _durationSeconds;
        private readonly int _maxHelpers;
        private readonly float _extraHelperSpeedBonus;
        private readonly uint _retentionTicks;

        private readonly List<ulong> _helpers = new(4);
        private float _progress;
        private uint _lastAdvanceTick;

        public HoldProgress(float durationSeconds, int maxHelpers, float extraHelperSpeedBonus, uint retentionTicks)
        {
            _durationSeconds = durationSeconds;
            _maxHelpers = maxHelpers;
            _extraHelperSpeedBonus = extraHelperSpeedBonus;
            _retentionTicks = retentionTicks;
        }

        public int HelperCount => _helpers.Count;
        public float Progress01 => Mathf.Clamp01(_progress / _durationSeconds);

        public bool Has(ulong playerId) => _helpers.Contains(playerId);
        public bool CanJoin(ulong playerId) => Has(playerId) || _helpers.Count < _maxHelpers;

        public bool Join(ulong playerId, uint tick)
        {
            if (!CanJoin(playerId)) return false;
            if (_helpers.Count == 0 && tick - _lastAdvanceTick > _retentionTicks) _progress = 0f; // retention expired
            if (!Has(playerId)) _helpers.Add(playerId);
            return true;
        }

        public void Leave(ulong playerId) => _helpers.Remove(playerId);
        public void ClearHelpers() => _helpers.Clear();

        /// <summary>Returns true each time the duration is reached; the remainder carries over for repeating holds.</summary>
        public bool Advance(float deltaSeconds, uint tick)
        {
            if (_helpers.Count == 0) return false;

            _progress += deltaSeconds * (1f + (_helpers.Count - 1) * _extraHelperSpeedBonus);
            _lastAdvanceTick = tick;
            if (_progress < _durationSeconds) return false;

            _progress -= _durationSeconds;
            return true;
        }
    }

    /// <summary>
    /// A place that holds one item. Implements place and take once for stations, the assembly bench,
    /// the drop-chute and the mailbox. Host-authoritative; Content replicates.
    /// </summary>
    public class ItemSocket : MonoBehaviour
    {
        private Predicate<ItemValue> _accepts;

        public ItemValue Content { get; private set; }
        public bool IsEmpty => Content.IsNone;
        public event Action<ItemValue> OnContentChanged;

        /// <summary>Set once by the owning object (a station accepts only items one of its recipes can use).</summary>
        public void SetFilter(Predicate<ItemValue> filter) => _accepts = filter;

        public BlockedReason CanPlace(IInteractor interactor)
        {
            if (!IsEmpty) return BlockedReason.Occupied;
            if (interactor.HandsFree) return BlockedReason.HandsEmpty;
            return _accepts == null || _accepts(interactor.Hands) ? BlockedReason.None : BlockedReason.WrongItem;
        }

        public BlockedReason CanTake(IInteractor interactor)
        {
            if (IsEmpty) return BlockedReason.NotReady;
            return interactor.HandsFree ? BlockedReason.None : BlockedReason.HandsFull;
        }

        /// <summary>Hands → socket. One synchronous transfer, so an item is never duplicated or lost.</summary>
        public bool TryPlace(IInteractor interactor)
        {
            if (CanPlace(interactor) != BlockedReason.None) return false;
            Set(interactor.ReleaseHands());
            return true;
        }

        /// <summary>Socket → hands.</summary>
        public bool TryTake(IInteractor interactor)
        {
            if (CanTake(interactor) != BlockedReason.None) return false;
            ItemValue item = Content;
            if (!interactor.TryTakeIntoHands(item)) return false;
            Set(ItemValue.None);
            return true;
        }

        /// <summary>Used by the owning object when it consumes or produces the content itself.</summary>
        public ItemValue Remove()
        {
            ItemValue item = Content;
            Set(ItemValue.None);
            return item;
        }

        public bool TryInsert(in ItemValue item)
        {
            if (!IsEmpty) return false;
            Set(item);
            return true;
        }

        private void Set(in ItemValue item)
        {
            Content = item;
            OnContentChanged?.Invoke(item);
        }
    }
}
```

### Trays, Holders and the Clock

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    /// <summary>Anything that can hold items whose clocks run.</summary>
    public interface IMaterialHolder
    {
        int Count { get; }
        ItemValue ItemAt(int index);
        void Replace(int index, in ItemValue item);   // None empties the place; a holder may refuse to keep the rest
        Vector3 Position { get; }
    }

    /// <summary>A row of items at one place. Host-authoritative; the items replicate.</summary>
    public class ItemTray : MonoBehaviour, IMaterialHolder
    {
        [SerializeField] private int _capacity;

        [Inject] private MaterialClock _clock;

        private readonly List<ItemValue> _items = new();   // SyncList

        public IReadOnlyList<ItemValue> Items => _items;
        public bool IsEmpty => _items.Count == 0;
        public bool IsFull => _items.Count >= _capacity;
        public int Count => _items.Count;
        public Vector3 Position => transform.position;
        public event Action OnChanged;

        public ItemValue ItemAt(int index) => _items[index];

        public bool Add(in ItemValue item)
        {
            if (IsFull || item.IsNone) return false;
            _items.Add(item);
            Report();
            return true;
        }

        public ItemValue TakeAt(int index)
        {
            ItemValue item = _items[index];
            _items.RemoveAt(index);
            Report();
            return item;
        }

        public void Replace(int index, in ItemValue item)
        {
            if (item.IsNone) _items.RemoveAt(index);
            else _items[index] = item;
            Report();
        }

        public void Clear()
        {
            _items.Clear();
            Report();
        }

        /// <summary>A job begins: from now on nothing here changes by itself.</summary>
        public void StopClocks()
        {
            for (int i = 0; i < _items.Count; i++) _items[i] = _items[i].WithClock(0);
            Report();
        }

        // On the host: _clock.Watch(this) when it spawns, _clock.Forget(this) when it despawns.
        private void Report() => OnChanged?.Invoke();
    }

    /// <summary>Host: ends the clocks of everything that is carried, stored or lying around. See The Material Clock.</summary>
    public sealed class MaterialClock
    {
        private const float ChecksPerSecond = 10f;

        [Inject] private IHostClock _hostClock;
        [Inject] private ItemCatalog _items;
        [Inject] private BurstService _bursts;

        private readonly List<IMaterialHolder> _holders = new();
        private uint _nextCheck;

        public event Action<ItemValue, ItemValue> OnEnded;   // before, after

        public void Watch(IMaterialHolder holder) => _holders.Add(holder);

        public void Forget(IMaterialHolder holder) => _holders.Remove(holder);

        /// <summary>Called on the host tick by the session.</summary>
        public void Tick()
        {
            if (_hostClock.Tick < _nextCheck) return;
            _nextCheck = _hostClock.Tick + _hostClock.ToTicks(1f / ChecksPerSecond);
            for (int i = _holders.Count - 1; i >= 0; i = Math.Min(i, _holders.Count) - 1)   // an end can take holders away
                Check(_holders[i]);
        }

        private void Check(IMaterialHolder holder)
        {
            for (int i = holder.Count - 1; i >= 0; i--)
            {
                ItemValue item = holder.ItemAt(i);
                if (item.ClockEndsAt == 0 || _hostClock.Tick < item.ClockEndsAt) continue;

                Vector3 place = holder.Position;
                ClockOutcome outcome = MaterialRules.Settle(item, _items, out ItemValue rest);
                holder.Replace(i, rest);
                OnEnded?.Invoke(item, rest);
                if (outcome == ClockOutcome.Burst) _bursts.Burst(place);
            }
        }
    }
}
```

### Player Components

What a player has belongs to `PlayerInventory` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)). Three components beside it on the player prefab belong here:

- **`PlayerInteractor`** finds the target, builds the prompt and routes the three inputs. It is the `IInteractor` that interactables see.
- **`LootCollector`** calls `PlayerInventory.Take` when the player walks over a `WorldItem` marked `AutoCollect`, a drop of a node or a mob. With a full backpack the drop stays where it is.
- **`PowderCarrier`** triggers the spill ([Vessels](#vessels)).

No key belongs to an item: dropping a unit and moving a weapon are calls of the backpack screen to `PlayerInventory`. What a player carries neither slows movement nor blocks a roll.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    /// <summary>
    /// What a player is holding: hands, two weapon slots and a backpack, each slot at a fixed place. A weapon drawn from a
    /// slot leaves the hands free for interactables: taking something puts it back first. Host-authoritative.
    /// </summary>
    public class PlayerCarrier : MonoBehaviour, IInteractor, IMaterialHolder
    {
        // SyncVar<ItemValue> _hands; SyncVar<sbyte> _drawnSlot; SyncList<ItemValue> _weapons (2), _backpack (every slot, empty ones None)

        [Inject] private InteractionSettings _settings;
        [Inject] private ItemCatalog _items;
        [Inject] private MaterialClock _clock;
        [Inject] private WorldItemSpawner _worldItems;

        public ulong PlayerId { get; private set; }
        public ItemValue Hands { get; private set; }
        public int DrawnSlot { get; private set; } = -1;              // the slot the weapon in the hands came from
        public bool HandsFree => Hands.IsNone || DrawnSlot >= 0;
        public IReadOnlyList<ItemValue> Backpack => _backpack;
        public ItemValue WeaponAt(int slot) => _weapons[slot];        // Combat attacks with these, never with the hands

        private readonly List<ItemValue> _weapons = new();
        private readonly List<ItemValue> _backpack = new();

        public event Action OnCarryChanged;

        public bool TryTakeIntoHands(in ItemValue item)
        {
            if (item.IsNone) return false;
            PutAwayDrawn();
            if (!Hands.IsNone) return false;
            SetHands(item);
            return true;
        }

        public ItemValue ReleaseHands()
        {
            ItemValue item = Hands;
            SetHands(ItemValue.None);
            return item;
        }

        public bool TryAddToBackpack(in ItemValue item)
        {
            int free = _backpack.FindIndex(slot => slot.IsNone);
            if (free < 0 || item.IsNone || !MaterialRules.FitsBackpack(item, _items)) return false;
            _backpack[free] = item;
            NotifyChanged();
            return true;
        }

        /// <summary>Host: what an expedition does to the treatments of the weapons in the slots (Exploration).</summary>
        public void ReplaceWeapon(int slot, in ItemValue weapon)
        {
            if (_weapons[slot].Equals(weapon)) return;      // the caller listens to OnCarryChanged
            _weapons[slot] = weapon;
            NotifyChanged();
        }

        // ---------- IMaterialHolder: 0 is the hands, then the backpack ----------

        public int Count => 1 + _backpack.Count;
        public ItemValue ItemAt(int index) => index == 0 ? Hands : _backpack[index - 1];
        public Vector3 Position => transform.position;

        public void Replace(int index, in ItemValue item)
        {
            if (index == 0) { SetHands(item); return; }

            // A block that has thawed is a liquid and does not stay in a backpack.
            bool stays = item.IsNone || MaterialRules.FitsBackpack(item, _items);
            _backpack[index - 1] = stays ? item : ItemValue.None;
            if (!stays) _worldItems.SpawnScattered(item, transform.position, 0.6f, gameObject.scene, false);
            NotifyChanged();
        }

        private void PutAwayDrawn()
        {
            if (DrawnSlot < 0 || !_weapons[DrawnSlot].IsNone) return;
            _weapons[DrawnSlot] = Hands;
            SetHands(ItemValue.None);
        }

        private void SetHands(in ItemValue item, int drawnSlot = -1)
        {
            Hands = item;
            DrawnSlot = drawnSlot;
            NotifyChanged();
        }

        private void NotifyChanged()
        {
            _clock.Watch(this);
            OnCarryChanged?.Invoke();
        }
    }

    /// <summary>Finds the best target in front of the player, offers its options and routes input to one of them.</summary>
    [RequireComponent(typeof(PlayerCarrier))]
    public class PlayerInteractor : MonoBehaviour
    {
        [SerializeField] private float _reach;            // Interaction › Targeting
        [SerializeField] private float _facingWeight = 2f;
        [SerializeField] private LayerMask _interactableMask;

        private readonly Collider[] _hits = new Collider[16];
        private readonly InteractionOption[] _options = new InteractionOption[8];
        private PlayerCarrier _carrier;
        private IContinuousInteractable _activeHold;
        private InteractionOption? _pressOption;
        private InteractionOption? _holdOption;

        public IInteractable CurrentTarget { get; private set; }
        public bool IsHolding => _activeHold != null;

        public event Action<InteractionPrompt?> OnPromptChanged;
        public event Action<bool> OnContinuousStateChanged; // true = started (movement adds LockReason.Interaction)

        private void Awake() => _carrier = GetComponent<PlayerCarrier>();

        /// <summary>Local client, 10 Hz: pick the target and build the prompt from its options.</summary>
        public void RefreshTarget()
        {
            CurrentTarget = FindBestTarget();
            _pressOption = _holdOption = null;

            if (CurrentTarget == null) { OnPromptChanged?.Invoke(null); return; }

            int count = CurrentTarget.GetOptions(_carrier, _options);
            for (int i = 0; i < count; i++)
            {
                // Options are ordered by importance; the first of each trigger is the one input reaches.
                if (_options[i].Trigger == InteractionTrigger.Press) _pressOption ??= _options[i];
                else _holdOption ??= _options[i];
            }

            OnPromptChanged?.Invoke(new InteractionPrompt(CurrentTarget.NameKey, _pressOption, _holdOption));
        }

        private IInteractable FindBestTarget()
        {
            Vector3 origin = transform.position + transform.forward * (_reach * 0.5f);
            int count = Physics.OverlapSphereNonAlloc(origin, _reach * 0.5f, _hits, _interactableMask);

            IInteractable best = null;
            float bestScore = float.MaxValue;
            for (int i = 0; i < count; i++)
            {
                if (!_hits[i].TryGetComponent(out IInteractable candidate)) continue;
                Vector3 to = candidate.Transform.position - transform.position;
                float score = to.magnitude + _facingWeight * (Vector3.Angle(transform.forward, to) / 180f);
                if (score < bestScore) { bestScore = score; best = candidate; }
            }
            return best;
        }

        // ---------- Host side: executed after the intent (target, option ID, phase) passed validation ----------

        public bool ExecutePress(IInstantInteractable target, byte optionId) =>
            target.Interact(optionId, _carrier);

        public bool BeginHold(IContinuousInteractable target, byte optionId)
        {
            if (_activeHold != null || !target.Begin(optionId, _carrier)) return false;
            _activeHold = target;
            OnContinuousStateChanged?.Invoke(true);
            return true;
        }

        /// <summary>Called on button release, roll, hit taken, moving out of reach or disconnect.</summary>
        public void CancelHold()
        {
            if (_activeHold == null) return;
            _activeHold.End(_carrier);
            EndHold();
        }

        /// <summary>While holding: the object reports completion by no longer listing this player as a helper.</summary>
        public void HostTick()
        {
            if (_activeHold != null && !_activeHold.IsHeldBy(_carrier.PlayerId)) EndHold();
        }

        private void EndHold()
        {
            _activeHold = null;
            OnContinuousStateChanged?.Invoke(false);
        }
    }
}
```

- `OnContinuousStateChanged` sets and clears `LockReason.Interaction` through `PlayerMovementController.SetLock`, and `OnRollStarted` calls `CancelHold()` ([_Movement_Module](../Movement/_Movement_Module.md#events)).
- Distance is measured to the collider (`Collider.ClosestPoint`), by the player and by the host. Its bounds reach metres too far for something long that stands at an angle, like the Armoury. Interactables use box and sphere colliders; `ClosestPoint` takes no concave mesh.
- Options are listed in order of importance: the first press and the first hold option are the ones input reaches. Those of the options button are all reached, in the order of the list.
- An object that offers a held option owns a `HoldProgress`, advances it in its own `HostTick`, and clears the helpers when the hold completes; that is what ends the hold for every helper.

---

## Testing Notes

- EditMode, `InventoryPress` with a fake `IInteractor`: it takes before it gives; it gives the first unit in the backpack that fits when there is nothing to take, or when the backpack is full; with neither it is blocked with a reason.
- EditMode: the hold a target offers is the same with an empty backpack and with a full one. An option of the options button is missing from the list while it cannot be done.
- EditMode, a store: it keeps to the first material until it is empty; a unit that faded inside still counts as that material; a paste taken from a Lidded Pot has its full clock, and one that lies in it has none.
- EditMode: a hold at a store moves as many units as it has room for and leaves the rest in the backpack.
- PlayMode, two peers: spilling by sprint, jump and roll; two players sweep the same pile and one gets it; the burst pushes both.
- PlayMode, two peers: two players press at an output with one unit in the same moment. One gets it, and the other's press does not turn into giving.

---

## Open Technical Questions

- **A held option in a list.** Whether the player holds the button on the chosen entry, or chooses first and holds then, is not decided.
- Text keys (`verb.place`, `station.assembly_bench`) need a naming rule once localisation is decided ([Presentation_Architecture](../Architectures/Presentation_Architecture.md#open-technical-questions)).

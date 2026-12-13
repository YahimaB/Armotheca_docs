---
id: _Interaction_Module
type: module
module: Interaction
namespace: Armotheca.Interaction
status: Draft
---

# Interaction Module

> **Design:** [_Interaction_System](../../GDD/02_Systems/Interaction/_Interaction_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Carry_Model](../../GDD/02_Systems/Interaction/M_Carry_Model.md) | [Technical Specifications](#technical-specifications) — `PlayerCarrier` |
| [M_Instant_Interaction](../../GDD/02_Systems/Interaction/M_Instant_Interaction.md) | [Architecture](#architecture--implementation-approaches) — `IInstantInteractable` |
| [M_Continuous_Interaction](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md) | [Architecture](#architecture--implementation-approaches) — `IContinuousInteractable`; [Networking](#networking) |
| [M_Targeting](../../GDD/02_Systems/Interaction/M_Targeting.md) | [Technical Specifications](#technical-specifications) — `PlayerInteractor` targeting |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | `InteractionPrompt` here; view in [_UI_Module](../UI/_UI_Module.md) |

---

## Technical Specifications

- **Two interaction contracts:** `IInstantInteractable` (executes press options) and `IContinuousInteractable` (begins and ends hold options; the object advances its own progress on the host tick). One object may implement both (e.g. a forge: press to load ore, hold to pump bellows).
- **Targeting:** `Physics.OverlapSphere` around a point in front of the player (reach: [Interaction › Targeting](../../GDD/06_Balancing/Interaction.md#targeting)) on an `Interactable` layer, scored by distance and facing angle. Runs at 10 Hz on the local client for prompts; validated by the host on use.
- **Carry state:** `PlayerCarrier` component holds the Hands item, the equipped weapon and the backpack contents.
- **Prompts:** Interactables list their options for the current player; `PlayerInteractor` builds an `InteractionPrompt` (target name, press option, hold option) from them and the UI reads it via an event.
- **Progress retention:** Continuous interactables keep progress for `ProgressRetentionSeconds` ([Interaction › Continuous Interaction](../../GDD/06_Balancing/Interaction.md#continuous-interaction)) after the last tick before decaying.
- **Performance budget:** Targeting query < 0.02 ms per local player; no per-frame allocations (use `OverlapSphereNonAlloc`).

---

## Architecture & Implementation Approaches

### Approach A: Interface Contracts + Central Interactor

**Key statements**
- `PlayerInteractor` finds the best target, shows its prompt and forwards input to it.
- Objects implement only the contract(s) they need: `IInstantInteractable`, `IContinuousInteractable`.
- Workstations, nodes, doors, sockets and downed players all plug into the same flow.
- Context rules (what the verb is with a given item in hand) live in each interactable and are kept consistent through a shared helper.

**Pros**
- New object types need no changes to the player code.
- Easy to test interactables in isolation.

**Cons**
- Context rules live in each interactable and must stay consistent.
- An object can offer only one instant and one continuous action, so a third action (the anvil strike) has to bypass the contract.
- Contracts take the concrete `PlayerCarrier` and call back into the player's interactor, so the dependency runs both ways.
- Helper counting and progress come from an abstract base class that objects with their own timing (resource nodes) cannot reuse.
- Place and take logic is rewritten in every station.

### Approach B: Data-Driven Interaction Table

**Key statements**
- A ScriptableObject maps `(item in hands, target type) → action`.
- `PlayerInteractor` looks the action up instead of asking the target.

**Pros**
- Designers edit rules without code.
- All context rules are visible in one asset.

**Cons**
- Harder to express station-specific logic (mini-games, multi-helper rules).
- The table grows with items × targets.
- Actions still need code, so the table adds an indirection without removing classes.

### Approach C: Contracts with Options, a Context Interface and Shared Sockets

**Key statements**
- `IInteractable.GetOptions` fills a caller-provided buffer with the options the object offers this player now: option ID, verb, trigger (press or hold), availability and a blocked-reason code.
- `PlayerInteractor` targets as in Approach A, shows the available options and maps press / hold input to one option.
- The two execution contracts stay: `IInstantInteractable` executes a press option; `IContinuousInteractable` begins, ticks and ends a hold option. Both receive the option ID.
- Contracts receive an `IInteractor` context (player ID, hands and backpack queries, item transfer requests) instead of `PlayerCarrier`.
- `ItemSocket` is a reusable component that implements place and take once; stations, the assembly bench, the chute and the mailbox compose it.
- Helper counting, progress and retention are a plain `HoldProgress` class used by composition; the abstract base class is removed.
- The intent RPC carries target, option ID and phase.

**Pros**
- An object offers any number of actions without type checks in the interactor.
- Stations, bench, chute and mailbox share one socket implementation.
- Interactables no longer reference player components and are testable with a fake context.
- Prompt and host validation read the same option list, so UI and host cannot disagree.
- Blocked reasons are codes the UI can localise.

**Cons**
- More structure up front than Approach A.
- Option IDs travel in RPCs and must stay stable per object type.
- The option list is rebuilt at the targeting rate and must stay allocation-free.

### Selected: Approach C

**Key decisions**
- Stations already need more than one press action (place, strike, take), which Approach A cannot express inside its contracts.
- Place and take is the most repeated interaction in the game and must be implemented once.
- Interactables must be testable without a player prefab.
- Station-specific logic stays in code, which rules out Approach B as the main mechanism.
- The existing contract names are kept so other modules and docs stay stable.

---

## Networking

- Clients send an **intent RPC**: `RequestInteract(targetNetworkId, kind, phase)` where phase is `Press`, `HoldStart`, `HoldStop`.
- The **host** re-runs `CanInteract` (distance, line of sight, busy state) and executes the interaction; item ownership changes are host-authoritative.
- Carried items, the backpack and the equipped weapon replicate on change as `SyncVar` / `SyncList`.
- Continuous progress is **ticked on the host** and replicated as a normalized value (≤ 10 Hz) for progress bars. Clients predict the bar locally and correct on update.
- Busy/exclusive locks (one player per anvil) live on the host to prevent double use.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `PlayerCarrier` | backpack capacity | [Interaction › Carry Model](../../GDD/06_Balancing/Interaction.md#carry-model) |
| Owners of a `HoldProgress` | duration, `ProgressRetentionSeconds`, helper bonus, max helpers | [Interaction › Continuous Interaction](../../GDD/06_Balancing/Interaction.md#continuous-interaction) |
| `PlayerInteractor` | reach | [Interaction › Targeting](../../GDD/06_Balancing/Interaction.md#targeting) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnCarryChanged` | Hands, weapon slot or backpack change | Movement (`IsCarrying`), HUD |
| `OnContinuousStateChanged` | A hold interaction starts / stops | Movement (`Lock`), animation |
| `OnProgressChanged` | Continuous progress changes | Prompt progress bar |

---

## Unity C# Reference Code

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
        bool HandsEmpty { get; }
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
            if (interactor.HandsEmpty) return BlockedReason.HandsEmpty;
            return _accepts == null || _accepts(interactor.Hands) ? BlockedReason.None : BlockedReason.WrongItem;
        }

        public BlockedReason CanTake(IInteractor interactor)
        {
            if (IsEmpty) return BlockedReason.NotReady;
            return interactor.HandsEmpty ? BlockedReason.None : BlockedReason.HandsFull;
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

### Player Components

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Interaction
{
    /// <summary>What a player is holding: hands, equipped weapon, expedition backpack. Host-authoritative.</summary>
    public class PlayerCarrier : MonoBehaviour, IInteractor
    {
        [SerializeField] private int _backpackCapacity;   // Interaction › Carry Model

        private readonly List<ItemValue> _backpack = new();

        public ulong PlayerId { get; private set; }      // set from the owning player when the character spawns
        public ItemValue Hands { get; private set; }
        public ItemValue EquippedWeapon { get; private set; }
        public IReadOnlyList<ItemValue> Backpack => _backpack;
        public bool HandsEmpty => Hands.IsNone;

        public event Action OnCarryChanged;

        public void Bind(ulong playerId) => PlayerId = playerId;

        public bool TryTakeIntoHands(in ItemValue item)
        {
            if (!HandsEmpty || item.IsNone) return false;
            Hands = item;
            OnCarryChanged?.Invoke();
            return true;
        }

        public ItemValue ReleaseHands()
        {
            ItemValue item = Hands;
            Hands = ItemValue.None;
            OnCarryChanged?.Invoke();
            return item;
        }

        /// <summary>Moves the weapon in hands to the weapon slot, swapping any equipped weapon into hands.</summary>
        public bool TryEquipFromHands()
        {
            if (Hands.Category != ItemCategory.Weapon) return false;
            (EquippedWeapon, Hands) = (Hands, EquippedWeapon);
            OnCarryChanged?.Invoke();
            return true;
        }

        public bool TryAddToBackpack(in ItemValue item)
        {
            if (_backpack.Count >= _backpackCapacity) return false;
            _backpack.Add(item);
            OnCarryChanged?.Invoke();
            return true;
        }

        /// <summary>Moves the backpack contents into the given list (drop-chute, ejection).</summary>
        public void EmptyBackpack(List<ItemValue> into)
        {
            into.AddRange(_backpack);
            _backpack.Clear();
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

- `OnContinuousStateChanged(true)` calls `PlayerMovementController.SetLock(LockReason.Interaction, true)` and `false` removes it; `PlayerCarrier.OnCarryChanged` updates `IsCarrying`. `PlayerMovementController.OnRollStarted` calls `CancelHold()` (see [Movement](../Movement/_Movement_Module.md)).
- An object lists its options in order of importance. A forge offers "place ore" as a press option while the player carries ore, and "pump" as a hold option when the forge is loaded and the player's hands are empty; the first press option and the first hold option are the ones input reaches.
- An object that offers a hold option owns a `HoldProgress`, advances it in its own `HostTick`, and clears the helpers when the hold completes; that is what ends the hold for every helper.

---

## Open Technical Questions

- `WorldItem`, the networked object that carries an `ItemValue` while the item lies in the world, is referenced by Exploration and Processing but not specified yet ([Gameplay_Architecture §4](../Architectures/Gameplay_Architecture.md#4-items-are-data)); it belongs in this module.
- Text keys (`verb.place`, `station.assembly_bench`) need a naming rule once localisation is decided ([Presentation_Architecture](../Architectures/Presentation_Architecture.md#open-technical-questions)).

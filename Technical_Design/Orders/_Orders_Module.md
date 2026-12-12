---
id: _Orders_Module
type: module
module: Orders
namespace: Armotheca.Orders
status: Draft
---

# Orders Module

> **Design:** [_Orders_System](../../GDD/02_Systems/Orders/_Orders_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Commission_Criteria](../../GDD/02_Systems/Orders/M_Commission_Criteria.md) | [Technical Specifications](#technical-specifications) — evaluation order; `CommissionOrder.Validate()` |
| [M_Letter_Flow](../../GDD/02_Systems/Orders/M_Letter_Flow.md) | [Architecture](#architecture--implementation-approaches) — `OrderManager`; [Networking](#networking) |
| Clients ([E_Adventurers_Guild](../../GDD/03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md), [E_Arcane_Academy](../../GDD/03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md), [E_City_Garrison](../../GDD/03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md), [E_SOS_Dispatch](../../GDD/03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md), [E_Eccentric_Collectors](../../GDD/03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md)) | `ClientArchetypeDefinition` ([Data](#data)) |
| [E_Mailbox_Nexus](../../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Outgoing Tube submission RPC ([Networking](#networking)) |
| [UI_Letter_Commission_Board](../../GDD/05_UI/World/UI_Letter_Commission_Board.md), [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md) | Events below; views in [_UI_Module](../UI/_UI_Module.md) |

---

## Technical Specifications

- **Active letter queue:** `maxActiveLetters` ([Orders › Letter Rules](../../GDD/06_Balancing/Orders.md#letter-rules)).
- **Letter lifespan:** per archetype in `ClientArchetypeDefinition` ([Orders › Client Archetypes](../../GDD/06_Balancing/Orders.md#client-archetypes)).
- **Evaluation:** Instant validation when a weapon is submitted to the Outgoing Tube. Criteria checked in order: weapon type → minimum quality tier → element → specific component material.
- **Stat model:** Validation reads only `AssembledWeapon.Type`, `Tier` (from `Quality`), `Element` and component material IDs. `BaseDamage` is not used by orders at this stage.
- **Generation:** `OrderGenerator` picks an archetype by weighted table gated by shop tier, then builds criteria only from materials obtainable through doors the team owns (purchased, see [Magic Doors](../Exploration/Door_Instances.md)).

---

## Architecture & Implementation Approaches

### Approach A: Data-Driven Archetypes + Pure Validation

**Key statements**
- `ClientArchetypeDefinition` (SO): weights, lifespan range, allowed weapon types, quality tier range, reward ranges, failure penalty, tier requirement.
- `CommissionOrder`: runtime letter with criteria, timer and rewards; `Validate()` is pure.
- `OrderManager`: owns the queue, ticks timers, handles submissions, raises events.

**Pros**
- New archetypes are pure data.
- Validation is unit-testable.

**Cons**
- A `ClientArchetype` enum duplicates the definitions, so a new archetype still edits code.
- Archetype-specific behaviour (the rejection penalty) is a condition inside `OrderManager`.
- `OrderCriteria` is one fixed class; each new kind of criterion edits the class and `Validate`.
- `CommissionOrder` combines data, timer and validation.
- Rejection reasons are text built by rules.
- Timers count seconds per frame instead of holding a deadline tick.

### Approach B: Subclass per Archetype

**Key statements**
- One class per archetype overrides generation and validation.

**Pros**
- Archetype-specific behaviour has an obvious home.

**Cons**
- Archetypes differ only in numbers and a few flags; subclasses add little.
- Designers cannot add an archetype without a programmer.

### Approach C: Approach A with Criteria as Specifications and Archetypes Fully in Data

**Key statements**
- An archetype is identified by its definition ID; the `ClientArchetype` enum is removed.
- Archetype-specific behaviour is a field of `ClientArchetypeDefinition` (for example, whether a rejection costs reputation).
- The criteria of an order are an ordered list of small `Criterion` values (kind + value).
- One pure evaluator per criterion kind returns pass or a `RejectionCode` (Specification pattern).
- `OrderRules.Validate` runs the evaluators in list order and stops at the first failure.
- The list order is the evaluation order of Technical Specifications: weapon type → quality tier → element → material.
- `RewardRules` computes gold and reputation.
- `OrderGenerator` is a pure function of archetypes, shop status, obtainable materials and a seeded RNG.
- An order stores its deadline as an absolute host tick.
- `OrderManager` remains the host authority: queue, submissions, replication, events.

**Pros**
- A new archetype is one asset.
- A new kind of criterion is one evaluator; existing ones are untouched.
- Criteria replicate as a few small values.
- The UI localises rejection codes.
- Generation is reproducible from a seed.

**Cons**
- A criterion's value is encoded generically (an enum value or an ID in one field), which is less type-safe than named fields.
- Every criterion kind needs a registered evaluator; a test must check coverage.
- The UI needs a code-to-text table.

### Selected: Approach C

**Key decisions**
- Archetypes must be addable by designers, so no enum and no per-archetype code.
- Criteria are the part of orders most likely to grow, so they must be open for extension.
- Letters replicate to every player and to late joiners, so they must be small flat values.
- Timers must follow host ticks.
- Approach B is rejected: archetypes differ in data, not in behaviour.

---

## Networking

- `OrderManager` runs on the host only. Letters replicate as `{ id, archetype ID, criteria, deadline tick, rewards }` on creation; clients compute the countdown locally from the deadline tick, so no timer corrections are sent.
- Submissions are host RPCs carrying the held weapon's network ID and the target order ID.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ClientArchetypeDefinition` | lifespan range, batch size, rewards, failure penalty | [Orders › Client Archetypes](../../GDD/06_Balancing/Orders.md#client-archetypes) |
| `ClientArchetypeDefinition` | weights, tier requirement | Not yet in balancing |
| `OrderSettings` | `MaxActiveLetters`, Flawless bonus | [Orders › Letter Rules](../../GDD/06_Balancing/Orders.md#letter-rules) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnOrderReceived` | A letter arrives | Board, audio |
| `OnOrderCompleted` | A delivery passes verification, after rewards are granted | Board, audio, VFX |
| `OnOrderRejected` | A delivery fails verification | Board rejection stamp |
| `OnOrderExpired` | A letter times out | Board, reputation |

---

## Unity C# Reference Code

### Data and Rules

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;
using Armotheca.Crafting;

namespace Armotheca.Orders
{
    /// <summary>A client archetype is identified by its ID; there is no enum of archetypes.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Orders/Client Archetype")]
    public class ClientArchetypeDefinition : ScriptableObject
    {
        [SerializeField] private List<WeaponType> _allowedWeaponTypes = new();
        [SerializeField] private List<string> _clientNameKeys = new();

        // Orders › Client Archetypes
        [field: SerializeField] public string ArchetypeId { get; private set; }
        [field: SerializeField] public float Weight { get; private set; }
        [field: SerializeField] public int RequiredShopTier { get; private set; }
        [field: SerializeField] public Vector2 LifespanSecondsRange { get; private set; }
        [field: SerializeField] public QualityTier MinTierFrom { get; private set; }
        [field: SerializeField] public QualityTier MinTierTo { get; private set; }
        [field: SerializeField] public bool MayRequireElement { get; private set; }
        [field: SerializeField] public bool MayRequireMaterial { get; private set; }
        [field: SerializeField] public Vector2Int BatchSizeRange { get; private set; }
        [field: SerializeField] public Vector2Int GoldRange { get; private set; }
        [field: SerializeField] public Vector2Int ReputationRange { get; private set; }
        [field: SerializeField] public int FailurePenaltyReputation { get; private set; }
        [field: SerializeField] public bool RejectionCostsReputation { get; private set; }

        public IReadOnlyList<WeaponType> AllowedWeaponTypes => _allowedWeaponTypes;
        public IReadOnlyList<string> ClientNameKeys => _clientNameKeys;
    }

    [CreateAssetMenu(menuName = "Armotheca/Orders/Order Settings")]
    public class OrderSettings : ScriptableObject
    {
        // Orders › Letter Rules
        [field: SerializeField] public int MaxActiveLetters { get; private set; }
        [field: SerializeField] public float FlawlessGoldMultiplier { get; private set; }
    }

    public enum CriterionKind : byte { WeaponType, MinimumTier, Element, Material }

    /// <summary>One requirement of a letter. Small and flat, so a letter replicates as a few values.</summary>
    public readonly struct Criterion
    {
        public readonly CriterionKind Kind;
        public readonly int Value;        // WeaponType, QualityTier or ElementType, by Kind
        public readonly string Id;        // material ID for Kind == Material

        private Criterion(CriterionKind kind, int value, string id) { Kind = kind; Value = value; Id = id; }

        public static Criterion OfType(WeaponType type) => new(CriterionKind.WeaponType, (int)type, null);
        public static Criterion AtLeast(QualityTier tier) => new(CriterionKind.MinimumTier, (int)tier, null);
        public static Criterion OfElement(ElementType element) => new(CriterionKind.Element, (int)element, null);
        public static Criterion WithMaterial(string materialId) => new(CriterionKind.Material, 0, materialId);
    }

    /// <summary>Why a delivery was refused. The UI maps codes to the letter's rejection text.</summary>
    public enum RejectionCode : byte { None, WrongWeaponType, QualityTooLow, WrongElement, MissingMaterial }

    /// <summary>Runtime letter. Changed only by OrderManager on the host.</summary>
    public sealed class CommissionOrder
    {
        public int OrderId { get; }                         // issued by the host
        public string ArchetypeId { get; }
        public string ClientNameKey { get; }
        public IReadOnlyList<Criterion> Criteria { get; }   // in evaluation order
        public int RequiredQuantity { get; }
        public uint DeadlineTick { get; }                   // absolute host tick
        public int RewardGold { get; }
        public int RewardReputation { get; }
        public int DeliveredCount { get; private set; }

        public bool IsFulfilled => DeliveredCount >= RequiredQuantity;
        public bool IsExpired(uint tick) => !IsFulfilled && tick >= DeadlineTick;

        public CommissionOrder(int orderId, string archetypeId, string clientNameKey, IReadOnlyList<Criterion> criteria,
                               int requiredQuantity, uint deadlineTick, int gold, int reputation)
        {
            OrderId = orderId;
            ArchetypeId = archetypeId;
            ClientNameKey = clientNameKey;
            Criteria = criteria;
            RequiredQuantity = requiredQuantity;
            DeadlineTick = deadlineTick;
            RewardGold = gold;
            RewardReputation = reputation;
        }

        internal void RegisterDelivery() => DeliveredCount++;
    }

    /// <summary>Validation: one pure evaluator per criterion kind, run in list order (Specification pattern).</summary>
    public static class OrderRules
    {
        private delegate RejectionCode Evaluator(in Criterion criterion, AssembledWeapon weapon);

        // Indexed by CriterionKind. A new kind adds one entry; existing evaluators are not touched.
        private static readonly Evaluator[] Evaluators =
        {
            (in Criterion c, AssembledWeapon w) => (int)w.Type == c.Value ? RejectionCode.None : RejectionCode.WrongWeaponType,
            (in Criterion c, AssembledWeapon w) => (int)w.Tier >= c.Value ? RejectionCode.None : RejectionCode.QualityTooLow,
            (in Criterion c, AssembledWeapon w) => (int)w.Element == c.Value ? RejectionCode.None : RejectionCode.WrongElement,
            (in Criterion c, AssembledWeapon w) =>
                w.Foundation.MaterialId == c.Id || w.Payload.MaterialId == c.Id ? RejectionCode.None : RejectionCode.MissingMaterial,
        };

        /// <summary>Returns the first failing criterion's code, so the most useful reason is reported.</summary>
        public static RejectionCode Validate(IReadOnlyList<Criterion> criteria, AssembledWeapon weapon)
        {
            for (int i = 0; i < criteria.Count; i++)
            {
                Criterion criterion = criteria[i];
                RejectionCode code = Evaluators[(int)criterion.Kind](criterion, weapon);
                if (code != RejectionCode.None) return code;
            }
            return RejectionCode.None;
        }
    }

    public static class RewardRules
    {
        public static int Gold(CommissionOrder order, AssembledWeapon lastDelivered, OrderSettings settings) =>
            lastDelivered.Tier == QualityTier.Flawless
                ? Mathf.RoundToInt(order.RewardGold * settings.FlawlessGoldMultiplier)
                : order.RewardGold;

        public static int RejectionPenalty(ClientArchetypeDefinition archetype) =>
            archetype.RejectionCostsReputation ? archetype.FailurePenaltyReputation : 0;
    }

    /// <summary>Builds the next letter. Pure: same inputs and seed, same letter.</summary>
    public static class OrderGenerator
    {
        public static CommissionOrder Generate(int orderId, IReadOnlyList<ClientArchetypeDefinition> archetypes, int shopTier,
                                               IReadOnlyList<string> obtainableMaterialIds, IHostClock clock, System.Random rng)
        {
            ClientArchetypeDefinition archetype = PickArchetype(archetypes, shopTier, rng);

            // Criteria are added in the evaluation order: type → tier → element → material.
            var criteria = new List<Criterion>(4)
            {
                Criterion.OfType(archetype.AllowedWeaponTypes[rng.Next(archetype.AllowedWeaponTypes.Count)]),
                Criterion.AtLeast((QualityTier)rng.Next((int)archetype.MinTierFrom, (int)archetype.MinTierTo + 1)),
            };
            // Material criteria are built only from what owned doors can supply. An element criterion is added
            // the same way (archetype.MayRequireElement) once obtainable elements are supplied.
            if (archetype.MayRequireMaterial && obtainableMaterialIds.Count > 0)
                criteria.Add(Criterion.WithMaterial(obtainableMaterialIds[rng.Next(obtainableMaterialIds.Count)]));

            float lifespan = Mathf.Lerp(archetype.LifespanSecondsRange.x, archetype.LifespanSecondsRange.y, (float)rng.NextDouble());

            return new CommissionOrder(
                orderId, archetype.ArchetypeId,
                archetype.ClientNameKeys[rng.Next(archetype.ClientNameKeys.Count)],
                criteria,
                rng.Next(archetype.BatchSizeRange.x, archetype.BatchSizeRange.y + 1),
                clock.Tick + clock.ToTicks(lifespan),
                rng.Next(archetype.GoldRange.x, archetype.GoldRange.y + 1),
                rng.Next(archetype.ReputationRange.x, archetype.ReputationRange.y + 1));
        }

        private static ClientArchetypeDefinition PickArchetype(IReadOnlyList<ClientArchetypeDefinition> archetypes, int shopTier,
                                                               System.Random rng)
        {
            float total = 0f;
            foreach (var a in archetypes) if (a.RequiredShopTier <= shopTier) total += a.Weight;

            double roll = rng.NextDouble() * total;
            ClientArchetypeDefinition last = null;
            foreach (var a in archetypes)
            {
                if (a.RequiredShopTier > shopTier) continue;
                last = a;
                roll -= a.Weight;
                if (roll <= 0d) return a;
            }
            return last;
        }
    }
}
```

### Order Manager

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Crafting;
using Armotheca.Progression;

namespace Armotheca.Orders
{
    /// <summary>Host-side owner of the letter queue, deadlines and submissions.</summary>
    public class OrderManager : MonoBehaviour, IRequiredMaterialsSource
    {
        [SerializeField] private OrderSettings _settings;
        [SerializeField] private List<ClientArchetypeDefinition> _archetypes;
        [SerializeField] private ShopProgressionManager _progression;   // same scene, lower layer

        [Inject] private IHostClock _clock;

        private readonly List<CommissionOrder> _activeOrders = new();
        private int _nextOrderId = 1;

        public IReadOnlyList<CommissionOrder> ActiveOrders => _activeOrders;
        public bool HasFreeSlot => _activeOrders.Count < _settings.MaxActiveLetters;

        public event Action<CommissionOrder> OnOrderReceived;
        public event Action<CommissionOrder> OnOrderExpired;
        public event Action<CommissionOrder, int, int> OnOrderCompleted;          // order, gold, reputation
        public event Action<CommissionOrder, RejectionCode, int> OnOrderRejected; // order, reason, reputation penalty

        /// <summary>Generates and queues the next letter if a slot is free. rng is the session's letter stream.</summary>
        public bool TryAddOrder(IReadOnlyList<string> obtainableMaterialIds, System.Random rng)
        {
            if (!HasFreeSlot) return false;

            var order = OrderGenerator.Generate(_nextOrderId++, _archetypes, _progression.TierIndex, obtainableMaterialIds, _clock, rng);
            _activeOrders.Add(order);
            OnOrderReceived?.Invoke(order);
            return true;
        }

        public void HostTick(uint tick)
        {
            for (int i = _activeOrders.Count - 1; i >= 0; i--)
            {
                CommissionOrder order = _activeOrders[i];
                if (!order.IsExpired(tick)) continue;

                _activeOrders.RemoveAt(i);
                OnOrderExpired?.Invoke(order);
            }
        }

        /// <summary>Called when a weapon is dropped into the Outgoing Tube for a chosen letter.</summary>
        public bool TrySubmitWeapon(AssembledWeapon weapon, int targetOrderId)
        {
            CommissionOrder order = Find(targetOrderId);
            if (order == null) return false;

            RejectionCode code = OrderRules.Validate(order.Criteria, weapon);
            if (code != RejectionCode.None)
            {
                OnOrderRejected?.Invoke(order, code, RewardRules.RejectionPenalty(FindArchetype(order.ArchetypeId)));
                return false; // the weapon returns to the player's hands
            }

            order.RegisterDelivery();
            if (!order.IsFulfilled) return true; // batch order: more units needed

            _activeOrders.Remove(order);
            int gold = RewardRules.Gold(order, weapon, _settings);
            _progression.AddRewards(gold, order.RewardReputation);   // state first, then the event
            OnOrderCompleted?.Invoke(order, gold, order.RewardReputation);
            return true;
        }

        /// <summary>Port for Exploration: materials that active letters ask for (population guarantees).</summary>
        public void CollectRequiredMaterialIds(ISet<string> results)
        {
            foreach (CommissionOrder order in _activeOrders)
                foreach (Criterion criterion in order.Criteria)
                    if (criterion.Kind == CriterionKind.Material) results.Add(criterion.Id);
        }

        private CommissionOrder Find(int orderId)
        {
            for (int i = 0; i < _activeOrders.Count; i++)
                if (_activeOrders[i].OrderId == orderId) return _activeOrders[i];
            return null;
        }

        private ClientArchetypeDefinition FindArchetype(string archetypeId)
        {
            for (int i = 0; i < _archetypes.Count; i++)
                if (_archetypes[i].ArchetypeId == archetypeId) return _archetypes[i];
            return null;
        }
    }
}
```

- Orders references Progression (a lower layer): it reads the shop tier for generation and grants commission rewards with `AddRewards`. `OnOrderCompleted` is a notification for views, raised after the rewards are applied.
- The caller of `TryAddOrder` still supplies the materials obtainable through owned doors; how those reach Orders without a reference to Exploration is an open question below.
- Flavour and rejection text are chosen by the UI from the archetype ID and the `RejectionCode`; rules produce no player-facing text.

---

## Testing Notes

- Validation order produces the most useful rejection message (type before quality before element).
- Batch orders complete only on the last unit; expiry mid-batch forfeits the whole order.
- Generator never produces criteria for materials behind doors the team has not purchased.

---

Views: [_UI_Module › Letter Commission Board](../UI/_UI_Module.md#letter-commission-board).

---

## Open Technical Questions

- How `OrderGenerator` obtains the materials obtainable through owned doors without referencing Exploration: the proposed `IObtainableMaterialsSource` port ([Module_Architecture §5](../Architectures/Module_Architecture.md#5-ports)).
- Reputation penalties for rejected and expired letters are raised as events only; applying them needs a penalty intent on `ShopProgressionManager`, which waits for the GDD rule on how reputation is lost.
- Prefix and folder for `OrderSettings` in [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects).

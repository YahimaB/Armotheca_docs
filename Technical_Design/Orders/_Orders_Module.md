---
id: _Orders_Module
type: module
module: Orders
namespace: Armotheca.Orders
status: Draft
---

# Orders Module

> **Design:** [_Orders_System](../../GDD/02_Systems/Orders/_Orders_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Commission_Criteria](../../GDD/02_Systems/Orders/M_Commission_Criteria.md) | [Technical Specifications](#technical-specifications) — evaluation order; `OrderRules.Validate` |
| [M_Letter_Flow](../../GDD/02_Systems/Orders/M_Letter_Flow.md) | [Architecture](#architecture--implementation-approaches) — `OrderManager`; [Networking](#networking) |
| Clients ([_Client_Roster](../../GDD/03_Entities/NPCs/Clients/_Client_Roster.md): [E_Adventurers_Guild](../../GDD/03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md), [E_Arcane_Academy](../../GDD/03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md), [E_City_Garrison](../../GDD/03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md), [E_SOS_Dispatch](../../GDD/03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md), [E_Eccentric_Collectors](../../GDD/03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md), [E_Celestial_Court](../../GDD/03_Entities/NPCs/Clients/E_Celestial_Court/E_Celestial_Court.md)) | `ClientArchetypeDefinition` ([Data](#data)) |
| [E_Mailbox_Nexus](../../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Outgoing Tube submission RPC ([Networking](#networking)) |
| [UI_Letter_Commission_Board](../../GDD/05_UI/World/UI_Letter_Commission_Board.md), [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md) | Events below; views in [_UI_Module › Letter Commission Board](../UI/_UI_Module.md#letter-commission-board) |

---

## Technical Specifications

- **Evaluation:** A weapon is validated the moment it is submitted to the Outgoing Tube. Criteria are checked in order: weapon type → minimum quality tier → element → Shape or Action → specific component stock, so the first failure is the most useful reason.
- **Dispatch:** The Outgoing Tube has a `StorageInventory` with one slot ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). It supplies its own `IItemFilter`, which takes a weapon of the chosen letter's weapon type. `InventoryTransfer.TryMoveFirstAccepted` moves the first weapon in the backpack that fits into it.
- **Rejection:** The host moves a rejected weapon from the tube back into the backpack, or into the hall's `SceneInventory` if the backpack is full.
- **Stat model:** `BaseDamage` is not used by orders at this stage.
- **Element:** `AssembledWeapon.Element`, which is the weapon's treatment while it has life left, never a property of its payload.
- **Generation:** An archetype is picked by weight among those whose reputation threshold is met. A letter starts from a weapon the team can make: a type with two stocks, and modifiers for the criteria that name one. `CanMake` is one rule for stocks and modifiers alike: every raw of its chain is obtainable through owned doors (the port `IObtainableMaterialsSource`, [Module_Architecture §5](../Architectures/Module_Architecture.md#5-ports)), and every station of its chain (and the modifier itself) is researched. The generator of the project works both lists out from the recipes ([_Crafting_Module](../Crafting/_Crafting_Module.md#data-and-rules)).
- **Guarantees:** an active letter names the raws of its stocks and modifiers to the realms, not only those of a named stock.
- **Penalties:** For a missed letter, and for a rejected weapon if the archetype says so, `OrderManager` takes the reputation with `AddRewards` and a negative amount.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Criteria as specifications and archetypes fully in data

**Key statements**
- `ClientArchetypeDefinition` (SO) holds everything specific to a client, including whether a rejection costs reputation. An archetype is identified by its ID; there is no enum, so a new one is one asset.
- The criteria of an order are an ordered list of small `Criterion` values (kind + value), which replicate cheaply.
- One pure evaluator per criterion kind returns pass or a `RejectionCode` (Specification pattern); a new kind adds one evaluator. Every kind needs one, which a test checks.
- `RewardRules` computes gold and reputation.
- `OrderGenerator` is a pure function of archetypes, shop status, obtainable materials and a seeded RNG.
- An order stores its deadline as an absolute host tick.
- `OrderManager` is the host authority: queue, submissions, replication, events.
- The UI chooses flavour and rejection text from the archetype ID and the `RejectionCode`; rules produce no player-facing text.

**Key decisions**
- Archetypes must be addable by designers without a programmer.
- Criteria are the part of orders most likely to grow, so they must be open for extension.
- Letters replicate to every player and to late joiners, so they must be small flat values.
- Timers must follow host ticks.

### Rejected

- **Approach A — Data-driven archetypes with an enum and fixed criteria:** a new archetype or criterion still edits code, and timers count seconds per frame instead of holding a deadline tick.
- **Approach B — Subclass per archetype:** archetypes differ in data, not in behaviour.

---

## Networking

- `OrderManager` runs on the host only. Letters replicate as `{ id, archetype ID, criteria, deadline tick, rewards }` on creation; clients compute the countdown locally from the deadline tick, so no timer corrections are sent.
- A submission is a host RPC with the letter's ID only. The host picks the weapon from the sender's backpack, validates it and moves a rejected one back, all in one call. Without a weapon of the letter's type in the backpack the submission is refused with a reason, and nothing is judged.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ClientArchetypeDefinition` | reputation threshold, weight, lifespan range, batch size, rewards, failure penalty | [Orders › Client Archetypes](../../GDD/06_Balancing/Orders.md#client-archetypes) |
| `ClientArchetypeDefinition` | minimum quality; chances to name an element, a stock, a Shape or an Action | [Orders › Client Demands](../../GDD/06_Balancing/Orders.md#client-demands) |
| `OrderSettings` | `MaxActiveLetters`, Flawless bonus, multiplier per tier of a named modifier | [Orders › Letter Rules](../../GDD/06_Balancing/Orders.md#letter-rules) |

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

**Status**
- The sample only raises a rejected or missed letter as an event. `OrderManager` also takes the reputation (see Technical Specifications).
- The generator of the build picks a whole weapon first and then asks for its properties (`TryGenerate`, `Blueprint`); the sample now shows that form, shortened. `Letter` is the build's struct for `CommissionOrder`.
- `TrySubmitWeapon` still gets a weapon that its caller has taken from the player. In the design the weapon comes out of the backpack through `InventoryTransfer`, and a rejected one goes back the same way.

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
        [field: SerializeField] public int RequiredReputation { get; private set; }
        [field: SerializeField] public bool OnlyInPrestige { get; private set; }
        [field: SerializeField] public Vector2 LifespanSecondsRange { get; private set; }
        [field: SerializeField] public QualityTier MinTierFrom { get; private set; }
        [field: SerializeField] public QualityTier MinTierTo { get; private set; }
        [field: SerializeField, Range(0f, 1f)] public float ElementChance { get; private set; }
        [field: SerializeField, Range(0f, 1f)] public float StockChance { get; private set; }
        [field: SerializeField, Range(0f, 1f)] public float ModifierChance { get; private set; }   // a Shape or an Action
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
        [field: SerializeField] public float GoldPerModifierTier { get; private set; }   // added to the multiplier for each named modifier
    }

    public enum CriterionKind : byte { WeaponType, MinimumTier, Element, Modifier, Stock }

    /// <summary>One requirement of a letter. Small and flat, so a letter replicates as a few values.</summary>
    public readonly struct Criterion
    {
        public readonly CriterionKind Kind;
        public readonly int Value;        // WeaponType, QualityTier, ElementType or ModifierId, by Kind
        public readonly string Id;        // stock ID for Kind == Stock

        private Criterion(CriterionKind kind, int value, string id) { Kind = kind; Value = value; Id = id; }

        public static Criterion OfType(WeaponType type) => new(CriterionKind.WeaponType, (int)type, null);
        public static Criterion AtLeast(QualityTier tier) => new(CriterionKind.MinimumTier, (int)tier, null);
        public static Criterion OfElement(ElementType element) => new(CriterionKind.Element, (int)element, null);
        public static Criterion WithModifier(ModifierId modifier) => new(CriterionKind.Modifier, (int)modifier, null);
        public static Criterion WithStock(string stockId) => new(CriterionKind.Stock, 0, stockId);
    }

    /// <summary>Why a delivery was refused. The UI maps codes to the letter's rejection text.</summary>
    public enum RejectionCode : byte { None, WrongWeaponType, QualityTooLow, WrongElement, MissingModifier, MissingStock }

    /// <summary>Runtime letter. Changed only by OrderManager on the host.</summary>
    public sealed class CommissionOrder
    {
        public int OrderId { get; }                         // issued by the host
        public string ArchetypeId { get; }
        public string ClientNameKey { get; }
        public IReadOnlyList<Criterion> Criteria { get; }   // in evaluation order
        public IReadOnlyList<string> RequiredRawIds { get; } // host only: for the guarantees of the realms
        public int RequiredQuantity { get; }
        public uint DeadlineTick { get; }                   // absolute host tick
        public int RewardGold { get; }
        public int RewardReputation { get; }
        public int DeliveredCount { get; private set; }

        public bool IsFulfilled => DeliveredCount >= RequiredQuantity;
        public bool IsExpired(uint tick) => !IsFulfilled && tick >= DeadlineTick;

        public CommissionOrder(int orderId, string archetypeId, string clientNameKey, IReadOnlyList<Criterion> criteria,
                               IReadOnlyList<string> requiredRawIds, int requiredQuantity, uint deadlineTick, int gold, int reputation)
        {
            OrderId = orderId;
            ArchetypeId = archetypeId;
            ClientNameKey = clientNameKey;
            Criteria = criteria;
            RequiredRawIds = requiredRawIds;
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
            (in Criterion c, AssembledWeapon w) => w.Element.HasValue && (int)w.Element.Value == c.Value ? RejectionCode.None : RejectionCode.WrongElement,
            (in Criterion c, AssembledWeapon w) => Carries(w, (ModifierId)c.Value) ? RejectionCode.None : RejectionCode.MissingModifier,
            (in Criterion c, AssembledWeapon w) =>
                w.Foundation.StockId == c.Id || w.Payload.StockId == c.Id ? RejectionCode.None : RejectionCode.MissingStock,
        };

        private static bool Carries(AssembledWeapon weapon, ModifierId modifier) =>
            (weapon.Has(ModifierGroup.Shape) && weapon.IdOf(ModifierGroup.Shape) == modifier)
            || (weapon.Has(ModifierGroup.Action) && weapon.IdOf(ModifierGroup.Action) == modifier);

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

    /// <summary>
    /// Builds the next letter. Pure: same inputs and seed, same letter. It first picks a weapon the team can make and then
    /// asks for properties of that weapon, so a letter is never impossible.
    /// </summary>
    public static class OrderGenerator
    {
        /// <summary>Whether everything these raws and researches stand for is at hand.</summary>
        public delegate bool CanMake(IReadOnlyList<string> rawIds, IReadOnlyList<string> researchIds);

        /// <summary>Null if none of the clients wants anything the team can make.</summary>
        public static CommissionOrder Generate(int orderId, IReadOnlyList<ClientArchetypeDefinition> writers, CraftingCatalog crafting,
                                               CanMake canMake, OrderSettings settings, IHostClock clock, System.Random rng)
        {
            List<StockDefinition> stocks = crafting.Stocks.FindAll(stock => canMake(stock.RawIds, stock.ResearchIds));
            if (!TryPickWeapon(writers, crafting, stocks, rng, out ClientArchetypeDefinition client, out WeaponTypeDefinition type,
                               out StockDefinition foundation, out StockDefinition payload)) return null;

            var tier = (QualityTier)rng.Next((int)client.MinTierFrom, (int)client.MinTierTo + 1);
            var criteria = new List<Criterion>(5) { Criterion.OfType(type.Type), Criterion.AtLeast(tier) };
            var raws = new HashSet<string>(foundation.RawIds);
            raws.UnionWith(payload.RawIds);
            float gold = 1f;

            // In evaluation order: element, modifier, stock.
            if (rng.NextDouble() < client.ElementChance && TryPick(ModifierGroup.Element, out ModifierDefinition element))
                Ask(element, Criterion.OfElement(element.Element));
            ModifierGroup other = rng.Next(2) == 0 ? ModifierGroup.Shape : ModifierGroup.Action;
            if (rng.NextDouble() < client.ModifierChance && TryPick(other, out ModifierDefinition modifier))
                Ask(modifier, Criterion.WithModifier(modifier.Id));
            if (rng.NextDouble() < client.StockChance)
                criteria.Add(Criterion.WithStock((rng.Next(2) == 0 ? foundation : payload).StockId));

            return Write(orderId, client, criteria, new List<string>(raws), tier, payload, gold, settings, clock, rng);   // lifespan, batch, rewards as before

            bool TryPick(ModifierGroup group, out ModifierDefinition picked)
            {
                List<ModifierDefinition> known = crafting.Modifiers.FindAll(m => m.Group == group && canMake(m.RawIds, m.ResearchIds));
                picked = known.Count == 0 ? null : known[rng.Next(known.Count)];
                return picked != null;
            }

            void Ask(ModifierDefinition asked, in Criterion criterion)
            {
                criteria.Add(criterion);
                raws.UnionWith(asked.RawIds);
                gold += settings.GoldPerModifierTier * asked.Tier;
            }
        }
    }
}
```

- Left out of the samples: `TryPickWeapon` and `Write` here, `FindWriters` and `CanMake` in the manager. The first two are the build's code: a client by weight among those with a possible weapon, a random pair of stocks that fits one of its weapon types, then the numbers of the letter.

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
        [Inject] private CraftingCatalog _crafting;
        [Inject] private ResearchManager _research;
        [Inject] private IObtainableMaterialsSource _obtainable;

        private readonly List<CommissionOrder> _activeOrders = new();
        private int _nextOrderId = 1;

        public IReadOnlyList<CommissionOrder> ActiveOrders => _activeOrders;
        public bool HasFreeSlot => _activeOrders.Count < _settings.MaxActiveLetters;

        public event Action<CommissionOrder> OnOrderReceived;
        public event Action<CommissionOrder> OnOrderExpired;
        public event Action<CommissionOrder, int, int> OnOrderCompleted;          // order, gold, reputation
        public event Action<CommissionOrder, RejectionCode, int> OnOrderRejected; // order, reason, reputation penalty

        /// <summary>Generates and queues the next letter if a slot is free. rng is the session's letter stream.</summary>
        public bool TryAddOrder(System.Random rng)
        {
            if (!HasFreeSlot) return false;

            // FindWriters: archetypes whose reputation is met and that Prestige allows.
            // CanMake(rawIds, researchIds): all raws are in IObtainableMaterialsSource, all researches done in ResearchManager.
            var order = OrderGenerator.Generate(_nextOrderId++, FindWriters(), _crafting, CanMake, _settings, _clock, rng);
            if (order == null) return false;       // nobody wants anything the team can make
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
                return false; // the caller moves the weapon back into the backpack, or onto the floor
            }

            order.RegisterDelivery();
            if (!order.IsFulfilled) return true; // batch order: more units needed

            _activeOrders.Remove(order);
            int gold = RewardRules.Gold(order, weapon, _settings);
            _progression.AddRewards(gold, order.RewardReputation);   // state first, then the event
            OnOrderCompleted?.Invoke(order, gold, order.RewardReputation);
            return true;
        }

        /// <summary>Port for Exploration: the raws that active letters need (population guarantees). Kept per letter since it was generated.</summary>
        public void CollectRequiredMaterialIds(ISet<string> results)
        {
            foreach (CommissionOrder order in _activeOrders) results.UnionWith(order.RequiredRawIds);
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

---

## Testing Notes

- With two weapons in the backpack the tube takes the first of the letter's type and leaves the other; a rejected weapon is back in the backpack, or on the floor beside a player whose backpack is full.
- Validation order produces the most useful rejection message (type before quality before element).
- Batch orders complete only on the last unit; expiry mid-batch forfeits the whole order.
- Generator never asks for a stock or a modifier whose raws lie behind a door the team does not own, or whose chain has a station that is not researched; at the start of a campaign it asks for Iron swords and nothing else.
- A letter for an Element refuses a weapon whose treatment is spent, and takes one with an expedition left.

---

## Open Technical Questions

- Which weapon the tube takes when several in the backpack are of the letter's type is open in the design ([M_Letter_Flow › Open Questions](../../GDD/02_Systems/Orders/M_Letter_Flow.md#open-questions)): the first may fail the criteria while another would pass. Here it takes the first. A tube that prefers one that passes needs only another filter; a player who chooses needs the slot in the RPC.

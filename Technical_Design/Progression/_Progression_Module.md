---
id: _Progression_Module
type: module
module: Progression
namespace: Armotheca.Progression
status: Draft
---

# Progression Module

> **Design:** [_Progression_System](../../GDD/02_Systems/Progression/_Progression_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Currencies](../../GDD/02_Systems/Progression/M_Currencies.md) | [Technical Specifications](#technical-specifications) — `ProgressionSaveData` |
| [M_Workshop_Tiers](../../GDD/02_Systems/Progression/M_Workshop_Tiers.md) | [Architecture](#architecture--implementation-approaches) — `ShopTierDefinition` ladder, offers; [Tier Assets](#tier-assets) |
| [M_Door_Purchase](../../GDD/02_Systems/Exploration/M_Door_Purchase.md) | [Technical Specifications](#technical-specifications) — `TryPurchaseDoor`; [Door Assets](#door-assets) |
| [L00_Workshop](../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) | Workshop expansion per tier ([Technical Specifications](#technical-specifications)) |

---

## Technical Specifications

- **State:** Current tier, gold, reputation, emergency tokens, owned doors, unlocked blueprints.
- **Tier data:** `ShopTierDefinition` ScriptableObjects (cost, reputation threshold, unlocked stations, unlocked archetypes, workshop layout prefab/scene section).
- **Door purchases:** Doors are defined by `DoorDefinition` (required tier + gold price, see [Magic Doors](../Exploration/Door_Instances.md)). A door is purchasable when `TierIndex >= RequiredTier` and gold ≥ price; purchased door IDs are stored in `OwnedDoorIds`. Doors flagged `OwnedAtStart` are added on a new save.
- **Persistence:** Saved after every tier upgrade and every completed commission, as JSON (decision pending vs binary, see [Technical Overview](../Technical_Overview.md)). Only the host saves; clients receive state on join.
- **Workshop expansion:** Each tier enables a pre-built section of the workshop scene (rooms, station slots, door frames) rather than spawning geometry at runtime.

---

## Architecture & Implementation Approaches

### Approach A: Data-Driven Tier Ladder

**Key statements**
- An ordered list of `ShopTierDefinition` assets; the manager compares requirements generically.
- `ShopProgressionManager` also holds currencies and sells doors defined by `DoorDefinition`.

**Pros**
- Adding or rebalancing tiers is data-only.
- No hard-coded numbers in code.

**Cons**
- `ShopProgressionManager` is wallet, tier ladder and door shop in one class.
- It references `DoorDefinition`, which creates the Progression ↔ Exploration cycle.
- Its mutable state is exposed to other modules.
- Each new purchasable kind (blueprints) adds another pair of `Can…` / `Try…` methods.
- Refusal reasons are text built by rules.

### Approach B: Hard-coded tier checks

**Key statements**
- Used in the first draft (`if tier == RusticForge && gold >= 2500`).

**Pros**
- Fast to write for a first prototype.

**Cons**
- Every balance change needs a code change.
- Rejected.

### Approach C: Wallet, Tier Ladder and Generic Offers

**Key statements**
- The data-driven ladder of Approach A is kept.
- `Wallet` is a plain class that owns gold, reputation and tokens and guards its own invariants.
- `TierLadder` is a plain class over the ordered `ShopTierDefinition` list.
- Anything that can be bought exposes an `Offer`: ID, cost and requirements (minimum tier, reputation threshold).
- Tier upgrades, doors and blueprints are offers.
- One pure rule, `PurchaseRules.CanBuy(state, offer)`, returns allowed or a refusal code.
- Doors supply their offer through the `IDoorOffer` port in Core, so Progression does not reference Exploration.
- Ownership is queried with `IsUnlocked(id)`; stations, archetypes and doors use the same query.
- `ShopProgressionManager` remains the host authority: it validates purchase intents, applies them, replicates absolute values and raises the events below.
- Other modules get read-only access to the state.

**Pros**
- A new purchasable kind is data.
- The Progression ↔ Exploration cycle disappears.
- The purchase rule is one pure, unit-tested function.
- Currency invariants live in one class.
- Refusal codes can be localised.

**Cons**
- An abstraction over only three kinds of purchase today.
- A new kind of requirement means extending the requirement model.
- The save shape must tell kinds of owned IDs apart, which is a migration once saves exist.

### Selected: Approach C

**Key decisions**
- Tiers, doors and blueprints follow the same rule: enough currency and a requirement met.
- The cycle flagged in [_Module_Map](../_Module_Map.md) must be removed before the assemblies are created.
- Orders, Exploration and Endgame read progression; the only way to change it is one of the manager's intents (Orders grants commission rewards with `AddRewards`).
- Approach B is rejected: balance changes must not need code.

---

## Networking

- Host-only `ShopProgressionManager`. Gold/reputation changes replicate as absolute values with change events.
- Tier upgrade is a host RPC from the upgrade ledger interaction; the host validates and broadcasts the new tier, and every client enables the matching workshop section.
- Door purchase is a host RPC from the door's price plaque (hold time: [Exploration › Doors](../../GDD/06_Balancing/Exploration.md#doors)); the host validates tier and gold and broadcasts `OnDoorPurchased`.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ShopTierDefinition` | gold cost, reputation threshold | [Progression › Workshop Tiers](../../GDD/06_Balancing/Progression.md#workshop-tiers) |
| `ShopTierDefinition` | unlocked stations and archetypes | [M_Workshop_Tiers](../../GDD/02_Systems/Progression/M_Workshop_Tiers.md) |
| `DoorDefinition` | required tier, gold price, owned at start | [Progression › Doors](../../GDD/06_Balancing/Progression.md#doors) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnCurrencyChanged` | Gold or reputation changes | HUD, board header |
| `OnUpgradeAffordabilityChanged` | An upgrade becomes (un)affordable | HUD hint, ledger glow |
| `OnTierUpgraded` | A tier is bought | Workshop sections, audio |
| `OnDoorPurchased` | A door is bought | Door state, plaque |

---

## Unity C# Reference Code

### Data and Rules

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Progression
{
    [CreateAssetMenu(menuName = "Armotheca/Progression/Shop Tier")]
    public class ShopTierDefinition : ScriptableObject
    {
        [SerializeField] private List<string> _unlockedStationIds = new();
        [SerializeField] private List<string> _unlockedArchetypeIds = new();

        // Progression › Workshop Tiers
        [field: SerializeField] public int TierIndex { get; private set; }             // 1, 2, 3
        [field: SerializeField] public string DisplayNameKey { get; private set; }
        [field: SerializeField] public int GoldCost { get; private set; }              // spent on upgrade
        [field: SerializeField] public int ReputationThreshold { get; private set; }   // not spent
        [field: SerializeField] public string WorkshopSectionId { get; private set; }

        public IReadOnlyList<string> UnlockedStationIds => _unlockedStationIds;
        public IReadOnlyList<string> UnlockedArchetypeIds => _unlockedArchetypeIds;
        // Doors are not listed here: each door declares its own required tier and price (IDoorOffer).
    }

    /// <summary>Why a purchase was refused. The UI maps codes to text.</summary>
    public enum RefusalCode : byte
    {
        None,
        AlreadyOwned,
        TierTooLow,
        NotEnoughGold,
        NotEnoughReputation,
        MaximumTierReached
    }

    /// <summary>Anything that can be bought: a tier upgrade, a door, a blueprint.</summary>
    public readonly struct Offer
    {
        public readonly string Id;
        public readonly int GoldCost;
        public readonly int RequiredTier;
        public readonly int RequiredReputation;   // a threshold; reputation is not spent

        public Offer(string id, int goldCost, int requiredTier = 0, int requiredReputation = 0)
        {
            Id = id;
            GoldCost = goldCost;
            RequiredTier = requiredTier;
            RequiredReputation = requiredReputation;
        }

        public static Offer ForDoor(IDoorOffer door) => new(door.DoorId, door.GoldPrice, requiredTier: door.RequiredTier);
    }

    /// <summary>The team's currencies. Guards its own invariants. Plain C#.</summary>
    public sealed class Wallet
    {
        public int Gold { get; private set; }
        public int Reputation { get; private set; }
        public int EmergencyTokens { get; private set; }

        public Wallet(int gold = 0, int reputation = 0, int emergencyTokens = 0)
        {
            Gold = gold;
            Reputation = reputation;
            EmergencyTokens = emergencyTokens;
        }

        public bool CanSpend(int gold) => gold >= 0 && Gold >= gold;

        public void Spend(int gold)
        {
            if (!CanSpend(gold)) throw new InvalidOperationException("Spend must be checked with PurchaseRules first.");
            Gold -= gold;
        }

        /// <summary>Rewards and penalties. Neither currency goes below zero.</summary>
        public void Add(int gold, int reputation)
        {
            Gold = Mathf.Max(0, Gold + gold);
            Reputation = Mathf.Max(0, Reputation + reputation);
        }
    }

    /// <summary>The ordered tiers. Hides the 1-based tier index from callers.</summary>
    public sealed class TierLadder
    {
        private readonly IReadOnlyList<ShopTierDefinition> _tiers;   // ordered by TierIndex

        public TierLadder(IReadOnlyList<ShopTierDefinition> orderedTiers) => _tiers = orderedTiers;

        public ShopTierDefinition Get(int tierIndex) => _tiers[tierIndex - 1];
        public bool HasNext(int tierIndex) => tierIndex < _tiers.Count;

        public Offer UpgradeOffer(int tierIndex)
        {
            ShopTierDefinition next = _tiers[tierIndex];
            return new Offer(next.name, next.GoldCost, requiredReputation: next.ReputationThreshold);
        }

        /// <summary>True if a station or archetype ID is unlocked by any tier up to the given one.</summary>
        public bool Unlocks(int tierIndex, string id)
        {
            for (int i = 0; i < tierIndex && i < _tiers.Count; i++)
                if (Contains(_tiers[i].UnlockedStationIds, id) || Contains(_tiers[i].UnlockedArchetypeIds, id)) return true;
            return false;
        }

        private static bool Contains(IReadOnlyList<string> list, string id)
        {
            for (int i = 0; i < list.Count; i++) if (list[i] == id) return true;
            return false;
        }
    }

    /// <summary>The one purchase rule. Pure.</summary>
    public static class PurchaseRules
    {
        public static RefusalCode CanBuy(in Offer offer, int tierIndex, Wallet wallet, bool alreadyOwned)
        {
            if (alreadyOwned) return RefusalCode.AlreadyOwned;
            if (tierIndex < offer.RequiredTier) return RefusalCode.TierTooLow;
            if (wallet.Reputation < offer.RequiredReputation) return RefusalCode.NotEnoughReputation;
            return wallet.CanSpend(offer.GoldCost) ? RefusalCode.None : RefusalCode.NotEnoughGold;
        }
    }

    /// <summary>
    /// A module's part of the save file. Declared here because SessionSave lives in this module;
    /// modules above Progression (Endgame) implement it for their own data.
    /// </summary>
    public interface ISaveSection
    {
        string SectionId { get; }      // stable key of the section inside the save file
        Type DataType { get; }         // the save shape, a plain serializable class
        object Capture();              // a copy, taken on the main thread
        void Restore(object data);     // null when the file has no such section
    }

    /// <summary>
    /// Save shape of this module (see Data_Architecture §5–6): string IDs and plain values only.
    /// The runtime model is the manager's wallet, tier and owned sets; this type is only a snapshot of them.
    /// </summary>
    [Serializable]
    public class ProgressionSaveData
    {
        public int TierIndex = 1;
        public int Gold;
        public int Reputation;
        public int EmergencyTokens;
        public List<string> OwnedDoorIds = new();
        public List<string> Blueprints = new();
    }
}
```

### Progression Manager

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Progression
{
    /// <summary>
    /// Host authority over the team's progression: validates purchase intents, applies them, replicates
    /// absolute values and raises events. Other modules only read.
    /// </summary>
    public class ShopProgressionManager : MonoBehaviour, ISaveSection
    {
        [SerializeField] private List<ShopTierDefinition> _tiers;   // ordered by TierIndex

        private readonly HashSet<string> _ownedDoorIds = new();
        private readonly HashSet<string> _blueprints = new();
        private TierLadder _ladder;
        private Wallet _wallet = new();
        private bool _lastAffordable;

        // ---------- Read-only view for other modules ----------

        public int TierIndex { get; private set; } = 1;
        public int Gold => _wallet.Gold;
        public int Reputation => _wallet.Reputation;
        public ShopTierDefinition CurrentTier => _ladder.Get(TierIndex);

        public bool IsDoorOwned(string doorId) => _ownedDoorIds.Contains(doorId);

        /// <summary>One ownership query for doors, blueprints, stations and archetypes.</summary>
        public bool IsUnlocked(string id) =>
            _ownedDoorIds.Contains(id) || _blueprints.Contains(id) || _ladder.Unlocks(TierIndex, id);

        public event Action<ShopTierDefinition> OnTierUpgraded;
        public event Action<int, int> OnCurrencyChanged;            // gold, reputation
        public event Action<bool> OnUpgradeAffordabilityChanged;
        public event Action<string> OnDoorPurchased;

        private void Awake() => _ladder = new TierLadder(_tiers);

        // ---------- Save (host) ----------

        /// <summary>Call when starting a new save.</summary>
        public void InitializeNewGame(IEnumerable<IDoorOffer> doors)
        {
            Restore(new ProgressionSaveData());
            foreach (IDoorOffer door in doors)
                if (door.OwnedAtStart) _ownedDoorIds.Add(door.DoorId);
        }

        public ProgressionSaveData Capture() => new()
        {
            TierIndex = TierIndex,
            Gold = _wallet.Gold,
            Reputation = _wallet.Reputation,
            EmergencyTokens = _wallet.EmergencyTokens,
            OwnedDoorIds = new List<string>(_ownedDoorIds),
            Blueprints = new List<string>(_blueprints),
        };

        string ISaveSection.SectionId => "progression";
        Type ISaveSection.DataType => typeof(ProgressionSaveData);
        object ISaveSection.Capture() => Capture();
        void ISaveSection.Restore(object data) => Restore((ProgressionSaveData)data ?? new ProgressionSaveData());

        public void Restore(ProgressionSaveData state)
        {
            TierIndex = state.TierIndex;
            _wallet = new Wallet(state.Gold, state.Reputation, state.EmergencyTokens);
            _ownedDoorIds.Clear();
            _ownedDoorIds.UnionWith(state.OwnedDoorIds);
            _blueprints.Clear();
            _blueprints.UnionWith(state.Blueprints);
            RaiseCurrencyChanged();
        }

        // ---------- Intents (host) ----------

        public void AddRewards(int gold, int reputation)
        {
            _wallet.Add(gold, reputation);
            RaiseCurrencyChanged();
        }

        /// <summary>A door is visible with a price plaque once its tier is reached.</summary>
        public bool IsDoorAvailable(IDoorOffer door) => !IsDoorOwned(door.DoorId) && TierIndex >= door.RequiredTier;

        public RefusalCode CheckDoor(IDoorOffer door) =>
            PurchaseRules.CanBuy(Offer.ForDoor(door), TierIndex, _wallet, IsDoorOwned(door.DoorId));

        public bool TryPurchaseDoor(IDoorOffer door)
        {
            if (CheckDoor(door) != RefusalCode.None) return false;

            _wallet.Spend(door.GoldPrice);
            _ownedDoorIds.Add(door.DoorId);
            RaiseCurrencyChanged();
            OnDoorPurchased?.Invoke(door.DoorId);
            return true;
        }

        public RefusalCode CheckUpgrade() =>
            _ladder.HasNext(TierIndex)
                ? PurchaseRules.CanBuy(_ladder.UpgradeOffer(TierIndex), TierIndex, _wallet, alreadyOwned: false)
                : RefusalCode.MaximumTierReached;

        public bool TryUpgrade()
        {
            if (CheckUpgrade() != RefusalCode.None) return false;

            _wallet.Spend(_ladder.UpgradeOffer(TierIndex).GoldCost);
            TierIndex++;
            OnTierUpgraded?.Invoke(CurrentTier);
            RaiseCurrencyChanged();
            return true;
        }

        private void RaiseCurrencyChanged()
        {
            OnCurrencyChanged?.Invoke(_wallet.Gold, _wallet.Reputation);

            bool affordable = CheckUpgrade() == RefusalCode.None;
            if (affordable == _lastAffordable) return;
            _lastAffordable = affordable;
            OnUpgradeAffordabilityChanged?.Invoke(affordable);
        }
    }
}
```

- Progression has no reference to Exploration: a door reaches it as an `IDoorOffer` ([_Core_Module](../Core/_Core_Module.md#shared-types)), implemented by `DoorDefinition`.
- A blueprint purchase is the same three lines as a door purchase with a blueprint offer; it is added when its GDD rule exists.

---

## Tier Assets

Values come from [Progression › Workshop Tiers](../../GDD/06_Balancing/Progression.md#workshop-tiers); unlocks from [M_Workshop_Tiers](../../GDD/02_Systems/Progression/M_Workshop_Tiers.md).

| Asset | Tier |
|---|---|
| `ShopTier_RusticForge` | 1 |
| `ShopTier_ArcaneAtelier` | 2 |
| `ShopTier_AstralArmotheca` | 3 |

## Door Assets

Values come from [Progression › Doors](../../GDD/06_Balancing/Progression.md#doors).

| Asset | Location |
|---|---|
| `Door_VerdantCorruption` | [L01_Verdant_Corruption](../../GDD/04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) |
| `Door_PyroclasticTrench` | [L02_Pyroclastic_Trench](../../GDD/04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md) |
| `Door_AstralQuarry` | [L03_Astral_Quarry](../../GDD/04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) |
| `Door_FrostbiteCavern` | [L04_Frostbite_Cavern](../../GDD/04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) |

---

## Open Technical Questions

- Save format (JSON or binary): [Technical Overview §8](../Technical_Overview.md#8-open-technical-decisions). `SaveStore` writes the file and `SessionSave` collects the `ISaveSection`s ([Data_Architecture §6](../Architectures/Data_Architecture.md#6-persistence)); migrations are written with the first schema change.
- Whether blueprints and emergency tokens (fields of `ProgressionSaveData`) are offers from the start or added when their GDD rules exist.

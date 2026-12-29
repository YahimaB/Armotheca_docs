---
id: _Progression_Module
type: module
module: Progression
namespace: Armotheca.Progression
status: Draft
---

# Progression Module

> **Design:** [_Progression_System](../../GDD/02_Systems/Progression/_Progression_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Research](#research) · [Gates](#gates) · [The Armoury](#the-armoury) · [Unity C# Reference Code](#unity-c-reference-code) · [Tier Assets](#tier-assets) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Currencies](../../GDD/02_Systems/Progression/M_Currencies.md) | [Technical Specifications](#technical-specifications) — `Wallet`, `ShopProgressionManager` |
| [M_Research](../../GDD/02_Systems/Progression/M_Research.md) | [Research](#research), [Gates](#gates), [The Armoury](#the-armoury) |
| [M_Door_Purchase](../../GDD/02_Systems/Exploration/M_Door_Purchase.md) | [Technical Specifications](#technical-specifications) — `PurchaseDoor`; door data in [Door_Instances](../Exploration/Door_Instances.md#data) |
| [L00_Workshop](../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) | Tower and Crucible Hall: [Gates](#gates) |
| [M_Workshop_Tiers](../../GDD/02_Systems/Progression/M_Workshop_Tiers.md) (cut) | [Tier Assets](#tier-assets): what is removed |

---

## Technical Specifications

- **Currencies:** `Wallet` owns gold, reputation and emergency tokens; blueprints are stored as owned IDs.
- **Door purchase:** [M_Door_Purchase](../../GDD/02_Systems/Exploration/M_Door_Purchase.md) sets the rule. `PurchaseDoor` checks the door's `IDoorOffer` with `PurchaseRules` and stores the door ID. Void rooms are offers too. **An offer that costs nothing is owned as soon as its requirements are met**, without a purchase: that is the first void room.
- **Persistence:** saved as JSON after every reward or penalty, delivered pattern weapon, finished research, door purchase, placed catalyst and completed ritual, and after a change of the stored stock (with a short delay). `SaveOnLeave` also saves when the session starts to end. Only the host saves; clients receive state on join. Schema 2 starts new campaigns only ([Tech_Tree_Data › IDs](../Processing/Tech_Tree_Data.md#ids)).
- **Size of the collection:** at most 300 pattern weapons, about 30 KB for a client that joins, nothing after that.

---

## Architecture & Implementation Approaches

### Selected: Approach D — Wallet, generic offers and a research tree as its own model

**Key statements**
- **Kept from the build:** `Wallet`, `Offer`, `PurchaseRules`, `ShopProgressionManager` for currencies and doors, `SessionSave` with its sections.
- **Replaced:** `TierLadder`, `ShopTierDefinition` and `RequestUpgrade` by `ResearchTree`, a plain model over a `ResearchCatalog`; `TierBarrier` by `ResearchGate`; the upgrade ledger by the lectern.
- `ResearchTree` knows what is done, what is chosen and how many points each research has. It answers every question others ask: is a tier open, reached, complete; is a research done; is this weapon a pattern weapon for the chosen research and what is it worth.
- `ResearchManager` is its host authority and a save section of its own. The weapons on the wall belong to `Armoury`, with the section `armoury`.
- **What a research unlocks is not listed anywhere.** Whoever offers something asks for its ID: `RecipeBook` for a station and a modifier, the building menu, the merchant, letters, gates. A new unlock needs no change here.
- Requirements of doors, rooms and gates are the same small value, `Requirement`.

**Key decisions**
- Wallet and research change for different reasons and at different times, so they are two components with two save sections.
- Judging a weapon needs Crafting, so Progression (L2) now references Crafting (L1).
- Progression must not reference Exploration, so a door reaches it through the `IDoorOffer` port ([_Core_Module](../Core/_Core_Module.md#shared-types)).

### Rejected

- **Approach A — Data-driven tier ladder in one manager:** wallet, tiers and door shop are one class that references `DoorDefinition`.
- **Approach B — Hard-coded tier checks:** every balance change needs a code change.
- **Approach C — The build's ladder of shop tiers with research as sub-steps:** tiers are not steps any more; two or three are open at the same time.
- **Approach E — Unlock lists on the research assets** (stations, doors, clients): the same fact in two places, and Progression would have to reference what lies above it.

---

## Networking

- `ShopProgressionManager` and `ResearchManager` are host-only authorities. Values replicate as absolute state: gold, reputation, tokens as `SyncVar`s; finished researches and owned doors as `SyncList`s of IDs; the chosen research as a `SyncVar`; points as a `SyncList` of `{id, points}`; the collection as a `SyncList<PatternWeapon>` on `Armoury`.
- **Traffic of the collection:** PurrNet sends a whole `SyncList` again after each change, about 30 KB per client with a full wall. Deliveries are minutes apart, so this is accepted.
- **Intents:** `RequestChoose(researchId)` from the lectern's screen. Delivering is an interaction option of the Armoury, so it runs through the interaction pipeline, and the host moves the weapon out of the backpack.
- **Two deliveries in one tick:** each is judged against the state after the one before. The second is refused if the first finished the research, and the weapon stays in the player's backpack.
- Door purchase is a host RPC from the door's price plaque (hold time: [Exploration › Doors](../../GDD/06_Balancing/Exploration.md#doors)).

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ResearchDefinition` (66 assets, generated) | tier, kind, ★, known at the start | [M_Research](../../GDD/02_Systems/Progression/M_Research.md#rules) |
| `ResearchDefinition` | cost | [Progression › Research](../../GDD/06_Balancing/Progression.md#research) |
| `ResearchCatalog` | all researches in the order of the tree; points per Quality tier | [Progression › Research](../../GDD/06_Balancing/Progression.md#research) |
| `DoorDefinition`, `VoidRoomDefinition` (Exploration) | required tier or ID, price | [Progression › Doors](../../GDD/06_Balancing/Progression.md#doors), [Void Rooms](../../GDD/06_Balancing/Progression.md#void-rooms) |
| `ResearchGate` (in scenes) | its `Requirement` | [M_Research › What the Workshop Tiers Gated](../../GDD/02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnCurrencyChanged` | Gold or reputation changes | HUD, board header |
| `OnDoorPurchased` | A door or a void room is bought | Door state, plaque |
| `ShopProgressionManager.OnRequirementsChanged` | The tree or the owned offers have changed, so a requirement may be met | Gates, free offers |
| `ResearchManager.OnChosen` | Another research is chosen | Tree screen, lectern, messages |
| `Armoury.OnDelivered` | A pattern weapon was hung up: weapon, points, by whom | Rack view, messages, audio |
| `ResearchManager.OnResearched` | A research is done | `RecipeBook`, gates, messages, music |
| `ResearchManager.OnChanged` | Any of the above, or a save was loaded | Whoever only refreshes |

---

## Research

- **Chosen research.** Exactly one or none. It has to be open and not done. When it is done, none is chosen until a player picks the next; nothing is chosen automatically, because the choice is the point.
- **Pattern weapon** (`ResearchTree.Judge`), first failing reason wins:

  | Check | `BlockedReason` |
  | --- | --- |
  | A research is chosen | `NothingChosen` |
  | Tier I or II: the weapon is a sword. Above: it carries a modifier whose tier is one below the research's (`AssembledWeapon.Has`, so a spent treatment does not count) | `NotAPattern` |
  | Its Quality tier is worth at least one point | `TooCrude` |

- **Points** go to the chosen research up to its cost; the rest is lost.
- **Tiers:** open(1) and open(2) are true; open(n) if a modifier of tier n − 1 is done. Reached(n) if n = 1 or any research of n that is not known at the start is done. Complete(n) if all of n are done.
- **Start of a campaign:** researches with `IsKnownAtStart` are done; they are not written into the save, so a later change of the start applies to old saves.

---

## Gates

```csharp
public enum RequirementKind : byte { None, Research, OpenTier, ReachedTier, CompleteTier, AnyStationOfTier, OwnedOffer }

[Serializable]
public struct Requirement { public RequirementKind Kind; public string Id; public int Tier; }
```

`ResearchGate` replaces `TierBarrier`: a scene object with a `Requirement` and the object that closes the way. It is local on every peer and refreshes on `ShopProgressionManager.OnRequirementsChanged`. `ShopProgressionManager.Meets` answers every requirement: an owned offer itself, the rest through the tree.

| Gate | Requirement |
| --- | --- |
| Rune veil of the Tower of Void Rooms | `Research` `SpiritStand` |
| Break of the horn | `AnyStationOfTier` 8 |
| Apex Arena in Verdant Corruption, Pyroclastic Trench, Astral Quarry, Frostbite Cavern | `CompleteTier` 3, 5, 6, 8 |
| Magic Doors | `OpenTier` of the door |
| First void room | `Research` `SpiritStand`, price 0 |
| Second, third, fourth void room | `OwnedOffer` of the room before, and gold |
| The ritual | None ([_Endgame_Module](../Endgame/_Endgame_Module.md)) |

An `IDoorOffer` carries a `Requirement`. `DoorPurchase` claims an offer that costs nothing as soon as its requirement is met. The drifting tip of the horn stays a barrier in the white-block build, as before.

---

## The Armoury

- **`Armoury`**, one networked object on the north-east wall, offers "deliver" to a player with a weapon in the backpack. Its text shows the chosen research and its points. Without a weapon in the backpack it offers nothing.
- **What it takes:** the first weapon in the backpack that is a pattern weapon for the chosen research (`InventoryTransfer.TryMoveFirstAccepted`). Its `IItemFilter` asks `Judge`. If `Judge` refuses every weapon there, the option is blocked with the `BlockedReason` of the first one: `NothingChosen`, `NotAPattern` or `TooCrude`.
- **What hangs there** is held in a `StorageInventory` of the Armoury that nobody takes from ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)). The weapon slots of a player are never asked: only the backpack is.
- **`ArmouryLectern`** before it is an `ILocalInteractable` like the merchant's stall: it raises `OnOpened` for the acting player, and `GameScreens` opens `TechnologyTreeScreen`.
- **`ArmouryRackView`**, one per tier, shows the weapons of the collection that paid for its tier, in the order of delivery. Its number of pegs is the sum of the costs of the tier's researches that are not known at the start. Columns stand 0.38 m apart, rows 0.32 m, ten rows at most, so a rack is as wide as its tier is dear and all eight take about 14 m of the wall. The generator checks that this fits between the corner and the tower.
- **Drawing up to 300 weapons** (planned; the build draws the blocks of each weapon without shadows and particles): the visual that `IItemPresenter` makes is baked into one mesh with vertex colours when a weapon is hung up, all with one material, and never moves again. Beyond 20 m a rack is not drawn. A name label shows for the weapon the player looks at from less than 3 m.

---

## Unity C# Reference Code

### Research

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;
using Armotheca.Crafting;

namespace Armotheca.Progression
{
    public enum ResearchKind : byte { Station, Modifier, Work }     // Work: a new work for a station of an earlier tier

    [CreateAssetMenu(menuName = "Armotheca/Progression/Research")]
    public class ResearchDefinition : ScriptableObject
    {
        [field: SerializeField] public string ResearchId { get; private set; }     // the ID of what it unlocks: "SpiritStand", "MaelstromDraught", "Forked"
        [field: SerializeField] public ResearchKind Kind { get; private set; }
        [field: SerializeField] public int Tier { get; private set; }
        [field: SerializeField] public bool IsStarred { get; private set; }
        [field: SerializeField] public int Cost { get; private set; }              // points
        [field: SerializeField] public bool IsKnownAtStart { get; private set; }
        [field: SerializeField] public string NeedsId { get; private set; }        // the research that comes first: the station of a new work
    }

    [CreateAssetMenu(menuName = "Armotheca/Progression/Research Catalog")]
    public class ResearchCatalog : ScriptableObject
    {
        [SerializeField] private List<ResearchDefinition> _researches = new();     // in the order of the tree
        [SerializeField] private int[] _pointsByQuality = new int[4];              // Crude to Flawless

        public IReadOnlyList<ResearchDefinition> Researches => _researches;
        public int PointsFor(QualityTier tier) => _pointsByQuality[(int)tier];

        public bool TryGet(string id, out ResearchDefinition research)
        {
            research = _researches.Find(candidate => candidate.ResearchId == id);
            return research;
        }
    }

    /// <summary>What the team knows and what it is working on. Plain C#; the manager replicates and saves it.</summary>
    public sealed class ResearchTree
    {
        private readonly ResearchCatalog _catalog;
        private readonly CraftingCatalog _crafting;
        private readonly HashSet<string> _done = new();
        private readonly Dictionary<string, int> _points = new();

        public ResearchTree(ResearchCatalog catalog, CraftingCatalog crafting)
        {
            _catalog = catalog;
            _crafting = crafting;
        }

        public ResearchDefinition Chosen { get; private set; }
        public int PointsOf(string id) => _points.TryGetValue(id, out int points) ? points : 0;

        public bool IsDone(string id) => _done.Contains(id) || (_catalog.TryGet(id, out ResearchDefinition research) && research.IsKnownAtStart);

        public bool IsOpen(int tier) => tier <= 2 || Any(tier - 1, research => research.Kind == ResearchKind.Modifier && IsDone(research.ResearchId));
        public bool IsReached(int tier) => tier <= 1 || Any(tier, research => _done.Contains(research.ResearchId));
        public bool IsComplete(int tier) => !Any(tier, research => !IsDone(research.ResearchId));

        public bool TryChoose(string id)
        {
            if (!_catalog.TryGet(id, out ResearchDefinition research) || !CanChoose(research)) return false;   // open tier, not done, and what it needs is done
            Chosen = research;
            return true;
        }

        public BlockedReason Judge(AssembledWeapon weapon)
        {
            if (Chosen == null) return BlockedReason.NothingChosen;
            if (!IsPattern(weapon, Chosen.Tier)) return BlockedReason.NotAPattern;
            return _catalog.PointsFor(weapon.Tier) > 0 ? BlockedReason.None : BlockedReason.TooCrude;
        }

        /// <summary>Pays for the chosen research. Returns true if it is done now. Ask Judge first.</summary>
        public bool Deliver(AssembledWeapon weapon)
        {
            ResearchDefinition research = Chosen;
            int points = Mathf.Min(research.Cost, PointsOf(research.ResearchId) + _catalog.PointsFor(weapon.Tier));
            _points[research.ResearchId] = points;
            if (points < research.Cost) return false;

            _done.Add(research.ResearchId);
            _points.Remove(research.ResearchId);
            Chosen = null;
            return true;
        }

        /// <summary>Everything but an owned offer, of which the tree knows nothing.</summary>
        public bool Meets(Requirement requirement) => requirement.Kind switch
        {
            RequirementKind.Research => IsDone(requirement.Id),
            RequirementKind.OpenTier => IsOpen(requirement.Tier),
            RequirementKind.ReachedTier => IsReached(requirement.Tier),
            RequirementKind.CompleteTier => IsComplete(requirement.Tier),
            RequirementKind.AnyStationOfTier => AnyStationOf(requirement.Tier),
            RequirementKind.OwnedOffer => false,
            _ => true,
        };

        private bool IsPattern(AssembledWeapon weapon, int tier)
        {
            if (tier <= 2) return weapon.Type == WeaponType.Sword;
            foreach (ModifierGroup group in Enum.GetValues(typeof(ModifierGroup)))
                if (weapon.Has(group) && _crafting.Modifier(weapon.IdOf(group)).Tier == tier - 1) return true;
            return false;
        }

        private bool AnyStationOf(int tier) => Any(tier, research => research.Kind == ResearchKind.Station && IsDone(research.ResearchId));

        private bool Any(int tier, Predicate<ResearchDefinition> matches)
        {
            foreach (ResearchDefinition research in _catalog.Researches)
                if (research.Tier == tier && matches(research)) return true;
            return false;
        }
    }

    /// <summary>One weapon on the wall, as it is replicated.</summary>
    public struct PatternWeapon
    {
        public ItemValue Weapon;
        public string ResearchId;      // what it paid for; its tier decides the rack
        public string DeliveredBy;     // display name of the player
    }

    /// <summary>Save section "research".</summary>
    [Serializable]
    public class ResearchSaveData
    {
        [Serializable]
        public class Progress { public string Id; public int Points; }

        [Serializable]
        public class Hung { public ItemRecord Weapon; public string ResearchId; public string DeliveredBy; }

        public List<string> Done = new();              // without those known at the start
        public List<Progress> Points = new();
        public string Chosen;
        public List<Hung> Collection = new();
    }
}
```

- `ItemValue` has readonly fields, which `JsonUtility` does not write; saves use a serializable mirror, `ItemRecord`, in Crafting (`ItemRecord.From(item)`, `ToItem()`), with modifiers by name. Stores ([_Automation_Module › Saving](../Automation/_Automation_Module.md#saving)) and the collection share it.
- `ResearchManager` wraps the tree: it applies intents, writes the `SyncList`s after each change, rebuilds a read-only tree on clients from them, and raises the events. `GrantAll()` and `Grant(id)`, host only, exist for the development starts.

### Currencies and Offers

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Progression
{
    /// <summary>Why a purchase was refused. The UI maps codes to text.</summary>
    public enum RefusalCode : byte { None, AlreadyOwned, RequirementMissing, NotEnoughGold }

    /// <summary>Anything that can be bought for gold: a door, a void room, goods of the merchant.</summary>
    public readonly struct Offer
    {
        public readonly string Id;
        public readonly int GoldCost;
        public readonly Requirement Requirement;

        public Offer(string id, int goldCost, Requirement requirement = default)
        {
            Id = id;
            GoldCost = goldCost;
            Requirement = requirement;
        }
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

        /// <summary>Rewards and penalties. No currency goes below zero.</summary>
        public void Add(int gold, int reputation, int emergencyTokens = 0)
        {
            Gold = Mathf.Max(0, Gold + gold);
            Reputation = Mathf.Max(0, Reputation + reputation);
            EmergencyTokens = Mathf.Max(0, EmergencyTokens + emergencyTokens);
        }
    }

    /// <summary>The one purchase rule. Pure.</summary>
    public static class PurchaseRules
    {
        public static RefusalCode CanBuy(in Offer offer, int gold, bool meetsRequirement, bool alreadyOwned)
        {
            if (alreadyOwned) return RefusalCode.AlreadyOwned;
            if (!meetsRequirement) return RefusalCode.RequirementMissing;
            return gold >= offer.GoldCost ? RefusalCode.None : RefusalCode.NotEnoughGold;
        }
    }

    /// <summary>
    /// A module's part of the save file. Declared here because SessionSave lives in this module;
    /// modules above Progression implement it for their own data.
    /// </summary>
    public interface ISaveSection
    {
        string SectionId { get; }      // stable key of the section inside the save file
        string Capture();              // JSON, taken on the main thread
        void Restore(string json);     // null when the file has no such section
    }

    /// <summary>Save section "progression".</summary>
    [Serializable]
    public class ProgressionSaveData
    {
        public int Gold;
        public int Reputation;
        public int EmergencyTokens;
        public List<string> OwnedDoorIds = new();
        public List<string> Blueprints = new();
        public CampaignStats Stats;
    }
}
```

- `ShopProgressionManager` keeps `RewardLetter`, `AddRewards`, `Pay`, `PurchaseDoor`, `IsDoorOwned` and `CheckDoor`. `TierIndex`, `Ladder`, `CurrentTier`, `CheckUpgrade`, `RequestUpgrade` and `OnTierChanged` go; their callers ask `ResearchManager` instead ([_Market_Module](../Market/_Market_Module.md), [_Orders_Module](../Orders/_Orders_Module.md)) or the reputation.

---

## Tier Assets

The assets of the cut workshop tiers (`Data/Progression/Tier_01` to `Tier_03`), `ShopTierDefinition`, `TierLadder`, `UpgradeLedger`, `LedgerScreen` and `TierUpgradePanel` are removed in the step that brings `ResearchManager`. `Settings_Progression` is replaced by `Catalog_Research`.

---

## Testing Notes

- EditMode, `ResearchTree`: at the start tiers I and II are open, III is not; Swift opens III and not IV; any sword pays for a Tier II research, a staff does not; a sword with Forked pays for Tier III, one with Heavy does not; a spent Burst does not; a Crude weapon is refused; of several weapons in the backpack the first pattern weapon is taken; points stay when the choice changes; the surplus of a Flawless weapon is lost.
- EditMode, content: the costs of each tier add up to the places in [Progression › Research](../../GDD/06_Balancing/Progression.md#research); every requirement in scenes and definitions names something that exists.
- Host and client: two players deliver the last weapon in the same tick; a client that joins sees every weapon on its rack.
- Save and load in the middle of a research, with a full collection.

## Open Technical Questions

- How the `StorageInventory` of the Armoury and the `SyncList<PatternWeapon>` go together: the list also holds points and names, and the wall should not send each weapon twice.
- Whether the player confirms which weapon is given is open in the design ([M_Research › Open Questions](../../GDD/02_Systems/Progression/M_Research.md#open-questions)). Here the first pattern weapon is taken without asking.
- Whether blueprints and emergency tokens (fields of `ProgressionSaveData`) are offers from the start or added when their GDD rules exist.

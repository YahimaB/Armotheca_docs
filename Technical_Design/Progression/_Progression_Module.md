---
id: _Progression_Module
type: module
module: Progression
namespace: Armotheca.Progression
status: Draft
---

# Progression Module

> **Design:** [_Progression_System](../../GDD/02_Systems/Progression/_Progression_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [The Treasury](#the-treasury) · [Research](#research) · [The Armoury](#the-armoury) · [The Merchant](#the-merchant) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Currencies](../../GDD/02_Systems/Progression/M_Currencies.md) | [The Treasury](#the-treasury) |
| [M_Research](../../GDD/02_Systems/Progression/M_Research.md) | [Research](#research), [The Armoury](#the-armoury) |
| [M_Void_Merchant](../../GDD/02_Systems/Progression/M_Void_Merchant.md), [E_Void_Merchant](../../GDD/03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) | [The Merchant](#the-merchant) |
| [M_Workshop_Save](../../GDD/02_Systems/Progression/M_Workshop_Save.md) | Not here: [_Core_Module › Saving](../Core/_Core_Module.md#saving) |
| [UI_Technology_Tree](../../GDD/05_UI/Screens/UI_Technology_Tree.md), [UI_Lectern_Marker](../../GDD/05_UI/World/UI_Lectern_Marker.md), [UI_Void_Merchant](../../GDD/05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../../GDD/05_UI/World/UI_Merchant_Marker.md), [UI_Treasury](../../GDD/05_UI/Hud/UI_Treasury.md) | The [Events](#events) here; the views in [_UI_Module › Technology Tree](../UI/_UI_Module.md#technology-tree), [Merchant](../UI/_UI_Module.md#merchant), [Treasury](../UI/_UI_Module.md#treasury) |

## Class Diagram

Simplified: research and the merchant, with what they ask. The values of the Armoury and the outcomes are not drawn.

```mermaid
classDiagram
    direction LR
    class Treasury {
        <<networked>>
        Gold : int
        Reputation : int
        Earn(gold, reputation)
        TrySpend(gold) bool
        LoseReputation(reputation) int
    }
    class ResearchCatalog {
        <<asset>>
        Researches : IReadOnlyList~Research~
        Tiers : IReadOnlyList~ResearchTier~
        TryGet(researchId, out research) bool
    }
    class ResearchTree {
        Chosen : Research
        Raws : IEnumerable~ItemDefinition~
        Knows(researchId) bool
        MissingFor(researchId) Research
        IsInGame(researchId) bool
        IsOpen(tier) bool
        IsReached(tier) bool
        IsComplete(tier) bool
        RefusalFor(research) ChoiceRefusal
        RefusalFor(unit) PatternRefusal
        WorthOf(weapon) int
        Follow(points, chosen)
    }
    class TeamResearch {
        <<networked>>
        Given : IReadOnlyList~GivenWeapon~
        OnOutcome : ResearchOutcome
    }
    class ResearchFlow {
        <<host>>
        Choose(position, playerId)
        Give(backpack, slot, position, playerId)
        SetPoints(research, points)
    }
    class Lectern {
        <<networked, target>>
    }
    class GoodsCatalog {
        <<asset>>
        Goods : IReadOnlyList~Goods~
        Gift : IEnumerable~Goods~
        GiftBelow : int
    }
    class Stall {
        PlaceCount : int
        HasGift : bool
        At(place) Offer
        RefusalOf(offer, backpack) BlockedReason
        Follow(lots)
    }
    class VoidMerchant {
        <<networked, target>>
        NewGoodsAt : uint
        OnOutcome : MerchantOutcome
    }
    class MerchantFlow {
        <<host>>
        Advance()
        Deliver()
        Buy(place, seenPrice, backpack, playerId)
    }

    ResearchTree o-- ResearchCatalog : reads
    TeamResearch ..> ResearchTree : is followed by
    ResearchFlow ..> ResearchTree : asks
    Lectern ..> ResearchFlow : hands on
    Stall o-- GoodsCatalog : reads
    Stall ..> ResearchTree : asks
    Stall ..> Treasury : asks
    VoidMerchant ..> Stall : is followed by
    VoidMerchant ..> MerchantFlow : ticks, hands on
    MerchantFlow ..> Stall : asks
    MerchantFlow ..> Treasury : uses
```

---

## Technical Specifications

- **Dependencies:** `Armotheca.Progression` is in layer L2. It references Core, Networking, Inventory, Interaction and Crafting: Networking for the names of players, the others because a weapon is judged and units are sold. Processing, Orders, Building and the interface ask it; it knows none of them, and names a station or a work by its ID only.
- **Where it stands:** one object `Team` in `Workshop` has the treasury and the research; the lectern, the racks and the stall are objects of their own beside the building floor.

---

## Architecture & Implementation Approaches

### Selected: Approach F — One module for what the team earns and spends, in three parts that share only the treasury

**Key statements**
- `Treasury` holds the gold and the reputation, and nothing else. It says nothing about what it was paid for: whoever adds to it or takes from it tells that.
- `ResearchTree` is the one place that answers whether something is researched. It is plain C# over the catalog, the points and the choice, and the same on every peer.
- Each of the other two parts has the shape of the letters in Orders: a networked component that only replicates (`TeamResearch`, `VoidMerchant`), a plain class with what the host does, which is tested without a network (`ResearchFlow`, `MerchantFlow`), and a target in the world that hands on what a player picked.
- What a research unlocks is listed nowhere. Whoever offers something asks for its ID: building for a piece, the stations for a work or a modifier, the merchant for a raw.

**Key decisions**
- The merchant is in this module, as its design is in this system. `master` had a module `Market`, because its goods went to three places that Progression must not know. All goods are units now that go into a backpack, and that is Inventory's.
- What is done is not stored: it follows from the points and the cost. So there is one truth, and a change of a cost applies to workshops that are saved.
- Saving is no part of it: modules below this one have something to save too, and it has no rule of the game in it ([_Core_Module › Saving](../Core/_Core_Module.md#saving)).

### Rejected

- **The treasury inside Orders until Progression is back:** whatever sells something would have to know the letters, and it would have to move out again.
- **Approach D of `master`,** one manager for the wallet, the doors, the statistics of the campaign and a part of the save: four jobs.
- **An unlock list on each research** (stations, doors, clients): the same fact in two places, and Progression would have to reference what lies above it.
- **An asset for each research:** nobody points at a single one, so a catalog with rows is enough.

---

## The Treasury

- **`Gold` and `Reputation`** are read by every peer.
- **`Earn(gold, reputation)`** is for the host, and so is **`LoseReputation(reputation)`**, which takes no more than there is and says how much that was. **`TrySpend(gold)`** takes gold where there is enough and says whether it did; what is given back is earned again.
- **It is registered** in the session scope by `ProgressionSessionInstaller`, as an object that is placed in the scene ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).

---

## Research

Design: [M_Research](../../GDD/02_Systems/Progression/M_Research.md).

- **`ResearchCatalog`** has a row for each research (`Research`: ID, kind, tier, star, cost, and for a new work the station it needs) and one for each tier (`ResearchTier`: its raws, and whether it is in the game). The ID is that of the station, of the item that a new work makes, or of the modifier.
- **`ResearchTree.Knows(id)`** is the question everybody asks. `MissingFor(id)` gives the research that is missing for it, `IsInGame(id)` whether it can be researched at all yet. An ID that no research has is known to everybody, as the assembly bench is. So **whatever is in the game and belongs to a later tier needs a row,** or it is open from the start; a test holds the catalog to the tree of the design.
- **A cost of 0** means known from the start.
- **A tier is open** when a modifier of the tier before is done, and only if it is in the game.
- **`Raws`** are those of every reached tier: the merchant sells them, and letters count on them.
- **`RefusalFor`** says why a research cannot be chosen, or why a unit does not pay for the chosen one, each in the order of the design. The window and the host ask the same.
- **`Chosen`** is null as soon as the research is done. The replicated value stays what it was, so nobody reads that one.
- **`ResearchFlow`** is the host's: `Choose`, `Give`, and `SetPoints` for a saved workshop and for tests, which tells nobody. Everything is changed before anything is told.

---

## The Armoury

Design: [M_Research › The Armoury](../../GDD/02_Systems/Progression/M_Research.md#the-armoury).

- **`Lectern`** offers one press, which is local and opens the window. It is an `IPickTarget` for the choice and an `IHandOverTarget` for a weapon ([_Interaction_Module › Handing Over](../Interaction/_Interaction_Module.md#handing-over)); the purpose of a weapon is the research that its player saw as chosen, and for another one it does not pay.
- **`GivenWeapon`** is one weapon of the collection: the unit, the research it paid for, and the name of the giver, because the player may be gone when somebody reads it. `TeamResearch` replicates the list.
- **`ArmouryRackView`,** one for each tier, shows those of its tier in the order in which they were given. It makes its places when it starts, as many as the tier costs points. The list of a late joiner has everything twice for a tick, so a rack never trusts its length.

---

## The Merchant

Design: [M_Void_Merchant](../../GDD/02_Systems/Progression/M_Void_Merchant.md).

- **Every offer has a place on the stall that never changes:** the gift, then the goods in the order of the catalog, then the larger backpack. A place may be empty. So what a player has picked can never turn into another offer.
- **`Stall.At(place)`** works an `Offer` out: the units of one piece, the price, how many are left. Raws follow from the reached tiers, the gift from the gold, the backpack from `TeamBackpacks` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)). Only what a delivery has drawn is stored, as one `Lot` for each place but that of the backpack: whether it was brought, how many are left, the discount. The gift is a lot like the others, with one piece in every delivery.
- **`Stall.RefusalOf`** is the one check, for the window and the host: `SoldOut`, `GoldMissing`, `NoRoomForIt`. All units of an offer have to fit together, so the gift is tried in a plan of the backpack (`SlotInventory.NewPlan`).
- **Buying** is a pick with the place and the price that was seen ([_Interaction_Module › Handing Over](../Interaction/_Interaction_Module.md#handing-over)). The host sells for no other price. That is also what keeps two players from buying two steps of the backpack with one intent each, so no two steps may cost the same; a test holds the sheet to it.
- **Gold, stall and units change in one go,** and are told afterwards.
- **`MerchantRules.Draw`** draws a delivery from a random source that is handed in. With the session the first goods are there, and nobody is told.

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `TeamResearch.OnOutcome` | Host → all | A research was chosen, paid into or done | A `ResearchOutcome`: the research, the weapon and its points, all points until now, who |
| `VoidMerchant.OnOutcome` | Host → all | New goods came, something was bought, the backpacks have grown | A `MerchantOutcome` |

- **Authority:** the host. A player's intents are those of Interaction: a pick at the lectern or the stall, and a weapon handed over at the lectern.
- **Replicated state:** gold and reputation, each as a `SyncVar`; the points as `SyncSlots<int>`, one for each research; the chosen one as its place in the catalog; the given weapons as a `SyncList`; the lots as `SyncSlots<Lot>`, one for each place of the stall but that of the backpack; the tick at which new goods come. A late joiner gets all of it with the objects.
- **On the wire** a research and one of the goods are their place in the catalog, which is the same for all peers of a version. Given weapons and outcomes carry the ID of their research. `ResearchPacker` writes both by hand, because they hold units.
- **An outcome can reach a client a moment before the state,** so it has its numbers with it.
- **Bandwidth:** a few messages a minute. A `SyncList` sends itself whole with each change; with a full Armoury of three racks that is about 2 KB every few minutes.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ResearchCatalog` (`Catalog_Researches`) | The tiers with their raws, and the kind, tier and star of each research | [M_Research › The Tree](../../GDD/02_Systems/Progression/M_Research.md#the-tree) |
| `ResearchCatalog` | Costs, and the points of a weapon | [Progression › Research](../../GDD/06_Balancing/Progression.md#research) |
| `GoodsCatalog` (`Catalog_Goods`) | Kind, item, stock, price, from when on | [Progression › Goods](../../GDD/06_Balancing/Progression.md#goods) |
| `MerchantSettings` (`Settings_Merchant`) | All | [Progression › Void Merchant](../../GDD/06_Balancing/Progression.md#void-merchant) |

- **Both catalogs are written by editor scripts** (**Armotheca › Build › Research** and **Goods**) from `ResearchTable` and `GoodsTable`, after the items and the stations: a research has its name from what it unlocks. `ProgressionSheetTests` hold them to the docs.
- **The catalog has researches of tiers that are not in the game** for what exists already and would otherwise be open from the start, such as Star-steel ([Research](#research)).

Runtime state: what is replicated ([Networking](#networking)). All of it is saved, as the sections `treasury`, `research` and `merchant` ([_Core_Module › Saving](../Core/_Core_Module.md#saving)). A research or goods that the catalog does not know any more are left out.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `Treasury.OnChanged` | One of the numbers is another one, on every peer | The treasury on the HUD, the letter board, the window of the merchant, `Stall` |
| `ResearchTree.OnChanged` | Somebody has chosen, a weapon has paid, something is known now; on every peer | The window of the lectern and its marker, `Stall`, `KnownWorks` for the stations, the building menu |
| `TeamResearch.OnGivenChanged` | Another weapon hangs in the Armoury | The racks, the window of the lectern |
| `TeamResearch.OnOutcome` | [Networking](#networking) | The messages, and the window for the player who gave the weapon |
| `Stall.OnChanged` | An offer has come, gone or changed, or the gold has; on every peer | The window of the merchant and its marker |
| `VoidMerchant.OnOutcome` | [Networking](#networking) | The messages |

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Progression/Runtime/Treasury.cs` | The gold and the reputation of the team |
| `Progression/Data/ResearchCatalog.cs`, `Research.cs`, `ResearchTier.cs` | The technology tree, one research and one tier of it |
| `Progression/Domain/ResearchTree.cs` | What the team knows and can research, and what a weapon is worth |
| `Progression/Domain/ResearchKind.cs`, `ChoiceRefusal.cs`, `PatternRefusal.cs` | What a research unlocks, why one cannot be chosen, why a weapon does not count |
| `Progression/Domain/GivenWeapon.cs` | A weapon of the Armoury |
| `Progression/Runtime/TeamResearch.cs` | The research of the team on every peer |
| `Progression/Runtime/ResearchFlow.cs` | Host: choosing, and how weapons pay |
| `Progression/Runtime/ResearchOutcome.cs`, `ResearchOutcomeKind.cs`, `ResearchPacker.cs` | What has happened to a research, and how it goes over the network |
| `Progression/Runtime/ResearchSave.cs`, `MerchantSave.cs` | Both as they are saved, and back. The treasury saves itself |
| `Progression/Runtime/Lectern.cs` | The target of the Armoury |
| `Progression/View/ArmouryRackView.cs` | The rack of one tier |
| `Progression/Data/GoodsCatalog.cs`, `Goods.cs`, `GoodsKind.cs` | Everything the merchant can sell, and one of it |
| `Progression/Data/MerchantSettings.cs` | The type of the asset `Settings_Merchant` |
| `Progression/Domain/MerchantRules.cs`, `Lot.cs` | What a delivery draws, and what it has made of one of the goods |
| `Progression/Domain/Offer.cs`, `OfferKind.cs` | One place of the stall as it is now |
| `Progression/Runtime/Stall.cs` | What is offered, for how much, and why it cannot be bought |
| `Progression/Runtime/MerchantFlow.cs` | Host: brings goods and sells them |
| `Progression/Runtime/VoidMerchant.cs` | The stall on every peer, and the target |
| `Progression/Runtime/MerchantOutcome.cs`, `MerchantOutcomeKind.cs` | What has happened at the stall |
| `Progression/ProgressionSessionInstaller.cs` | Registers all of it in the session scope |
| `Progression/Armotheca.Progression.asmdef` | The assembly of the module; references Core, Networking, Inventory, Interaction, Crafting, PurrNet and VContainer |
| `Editor/Progression/ResearchTable.cs`, `ResearchRow.cs`, `TierRow.cs`, `ResearchBuilder.cs` | The technology tree as a table, and what writes the catalog from it |
| `Editor/Progression/GoodsTable.cs`, `GoodsRow.cs`, `GoodsBuilder.cs` | The goods as a table, and what writes the catalog from it |
| `DevTools/ResearchLines.cs`, `MerchantLines.cs` | What the test client writes into its log of both |

---

## Testing Notes

- **EditMode (`ResearchTreeTests`),** with the catalog of the game: what is known at the start; open, reached and complete; what can be chosen; what counts as a pattern weapon and what it is worth; the order of the reasons.
- **EditMode (`ResearchFlowTests`),** without a network: choosing; a weapon that pays; the last point; points beyond the cost; two players at once; a weapon for another research than the one that was seen.
- **EditMode (`MerchantRulesTests`, `StallTests`, `MerchantFlowTests`):** what a delivery draws; every offer and every reason; the gift that comes, goes and comes back; buying, the last piece, a price that has changed; the steps of the backpack.
- **EditMode (`ResearchPackerTests`, `MerchantPackerTests`):** what goes over the network comes back the same.
- **EditMode (`ProgressionSheetTests`):** both catalogs and the settings against the docs; everything of a later tier that is in the game has its research; the racks.
- **EditMode (`ResearchWordsTests`, `MerchantWordsTests`):** the words of both windows.
- **PlayMode (`WorkshopStartTests`):** the real start, by key press: what can be built, a sword given at the lectern, and the modifier that is researched with it worked in.
- **PlayMode (`TechnologyTreeScreenTests`, `MerchantScreenTests`, `BackpackGrowthTests`):** both windows with keyboard and gamepad; a backpack that grows while it is open.
- **PlayMode, second process (`TwoPlayerResearchTests`, `TwoPlayerMerchantTests`):** a guest who joins late sees the same as the host, chooses, gives and buys.
- **With the letters** that pay into the treasury: [_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes).
- **Not tested:** two players who buy the last piece at the same moment over a real network.

---

## Waits for Later Steps

What `master` holds of the module and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Doors and void rooms for gold,** and gates that open with a tier (`Requirement`, `ResearchGate`, `IDoorOffer`): with Exploration. The tree answers what they ask.
- **The catalysts:** with Endgame.
- **Statistics of the campaign:** with Endgame, which shows them.
- **Drawing a full wall cheaply:** with the weapons of eight racks, as one mesh. With the later tiers: a rack has as many places as its tier costs points ([Progression › Research](../../GDD/06_Balancing/Progression.md#research)).

---
id: _Market_Module
type: module
module: Market
namespace: Armotheca.Market
status: Draft
---

# Market Module

> **Design:** [M_Void_Merchant](../../GDD/02_Systems/Progression/M_Void_Merchant.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

It also sells helpers for the void rooms.

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Void_Merchant](../../GDD/02_Systems/Progression/M_Void_Merchant.md) | [Technical Specifications](#technical-specifications) |
| [E_Void_Merchant](../../GDD/03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) | [Technical Specifications](#technical-specifications) — `MarketStall`, `MarketCounter` |
| [UI_Void_Merchant](../../GDD/05_UI/Screens/UI_Void_Merchant.md) | [Screen](#screen) |

## Technical Specifications

| Class | Job |
| --- | --- |
| `MarketRules` | Pure: rolls a delivery from the settings, the tiers the team has reached and a random source; works out the price |
| `MarketManager` | Host authority: offers, time, sale. Every peer reads |
| `MarketCounter` | Takes sold goods where they belong and remembers the parts nobody has taken yet; implements `IGoodsReceiver` |
| `MarketSave` | The section `market` of the save file: offers, remaining time, goods IDs of the parts on the counter |
| `MarketStall` | Opens the screen for the acting player |

- **Order of a sale:** check, take one from the stock, hand it over, pay. Paying comes last because it saves, so the file never holds only half of a sale.
- **The counter has a `StorageInventory`** ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)): only a sale puts units in. A player takes a part from it into the backpack with a press. A part that is dropped again lies in the hall's `SceneInventory` and is not saved.
- **Parts on the counter** appear on the host's next tick, whether bought or restored: the save is read while the workshop still spawns, too early for new networked objects.
- **First delivery:** once the workshop's progress has been loaded, unless the save already holds a stall.

- **What can come:** `AbstractGoodsDefinition.Requirement` is a `Requirement` ([_Progression_Module › Gates](../Progression/_Progression_Module.md#gates)): `ReachedTier` of the raw's tier for ingredients, for parts of the first tier in which a weapon can be made of them (shafts wait for the Core of Tier II); an imp additionally asks `IGoodsReceiver` whether a room has a place.
- **Goods are generated** from [Tech_Tree_Data](../Processing/Tech_Tree_Data.md): one `Goods_<Raw>` per raw with a price in the balancing sheet, the five plain parts of the first stocks, the imp.
- **Where they go:** ingredients onto the workshop's shelves; a part into the counter's inventory, as a component of Standard quality without modifiers; an imp to the first open void room that has room for one (`ImpCrewDirectory`).

## Architecture & Implementation Approaches

### Selected: Approach A — Goods as assets that hand themselves over

**Key statements**
- A kind of goods is a subclass of `AbstractGoodsDefinition`: it knows its name, when the team can use it and what happens when it is sold.
- It reaches the game only through `IGoodsReceiver`, so it can be tested without a scene.
- Goods of an existing kind are data only. A new kind is one class and, if needed, one method on the receiver.

**Key decisions**
- Ingredients, parts and imps go to three different places; more kinds are expected.
- The module is its own, because Progression must not know Automation or Crafting.

### Rejected

- **Approach B — One goods class with a type field:** every new kind changes the same switch in three places.
- **Approach C — Part of Progression:** would pull Crafting and Automation into layer L2.

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MarketSettings` | shelves, delivery time, discount chance and steps | [Progression › Void Merchant](../../GDD/06_Balancing/Progression.md#void-merchant) |
| `MaterialGoodsDefinition`, `PartGoodsDefinition`, `ImpGoodsDefinition` | price, requirement, stock range, amount, quality | [Progression › Goods](../../GDD/06_Balancing/Progression.md#goods) |

Runtime state: `MarketOffer` holds the goods ID, the stock and the discount. The price is never stored; every peer works it out.

## Networking

- **Authority:** the host rolls, sells and keeps the time.
- **Replicated:** the offers as a `SyncList`, the tick of the next delivery as a `SyncVar`. Late joiners get both.
- **Intent:** `RequestBuy(goodsId, price)`, with the price the player saw. The host refuses if it has changed.
- **Announcements:** delivery and sale are sent to everyone once and are not repeated for late joiners.

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnOffersChanged` | An offer changes | Screen, `MarketSave` |
| `OnDelivered` | New goods came; says if something is cheaper | Messages |
| `OnSold` | A piece was sold | Messages, sound |
| `MarketStall.OnOpened` | This machine's player opens the stall | `GameScreens` |

## Screen

`MarketScreen` shows gold and time, `MarketOfferPanel` the list, `MarketOfferWidget` one offer. `MarketMarker` is the sign above the stall. All are in the UI module.

## Testing Notes

- EditMode (`MarketTests`): mix, filter by reached tiers, discounts, prices, buying, refusals, a bought imp in the real void room, saving.
- Not tested yet: the stall in play, two players buying at once, the gamepad.

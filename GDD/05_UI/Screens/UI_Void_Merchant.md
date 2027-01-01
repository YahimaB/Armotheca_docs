---
id: UI_Void_Merchant
type: ui
category: Screens
status: Draft
---

# Void Merchant

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Merchant](../../../Technical_Design/UI/_UI_Module.md#merchant)

## Purpose

Shows everything on the stall at once, so a player decides in a few seconds. It opens with a press at the stall ([E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md)); the game goes on behind it.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Gold_Value` | Value, in the header | The gold of the team | [M_Currencies](../../02_Systems/Progression/M_Currencies.md) |
| `Time_Value` | Value, in the header | How long until new goods come | [M_Void_Merchant › New Goods](../../02_Systems/Progression/M_Void_Merchant.md#new-goods) |
| `Offers_Panel` | Panel with one `Offer_Widget` for each offer, in this order: the gift, the raws, the parts and the helper, the larger backpack | The goods | [M_Void_Merchant › The Goods](../../02_Systems/Progression/M_Void_Merchant.md#the-goods) |
| `Offer_Widget` | Widget, which is pressed to buy | The name with the number of units (`3 Iron Ore`), the price (`36 gold`, `Free`), a discount with the price before it (`−20%, was 45`), and where pieces are limited how many are left | [Progression › Goods](../../06_Balancing/Progression.md#goods) |
| `Backpack_Value` | Value, at the bottom | How many slots of this player's backpack are free | [M_Inventory_Player](../../02_Systems/Inventory/M_Inventory_Player.md) |
| `Close_Button` | Button | Back to the game | |

## States

- **Cannot be bought:** the offer is dimmed, and says why in the colour for bad news: not enough gold, sold out, no room in the backpack.
- **New goods:** the list changes at once. An offer that has gone is not selected any more, and none is until the player moves on. So a press that was meant for it never buys something else.

## Input & Navigation

- **It opens** on the first offer that can be bought.
- **Buying:** a click, or the submit button on an offer. The selection stays there, so several bundles are several presses.
- **Closing:** the back button and `Close_Button`. The window also closes by itself when the stall is out of reach.

## Used By

- [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md), [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md)

## Waits for Later Steps

- **Pictures of the goods, and a badge for the discount:** with the art style of the interface. `master` has a mockup.

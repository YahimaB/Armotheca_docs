---
id: M_Void_Merchant
type: mechanic
system: Progression
status: Draft
---

# The Void Merchant

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module › The Merchant](../../../Technical_Design/Progression/_Progression_Module.md#the-merchant)

## Summary

A stall in the workshop sells raws, a few finished parts and helpers, and a larger backpack for the team's gold. The raws are always there; the rest changes every few minutes, and some goods are cheaper for a while.

**Contents:** [The Goods](#the-goods) · [New Goods](#new-goods) · [Buying](#buying) · [A Free Bundle](#a-free-bundle)

## The Goods

The merchant brings only what the team can use ([M_Research › Tiers](M_Research.md#tiers)).

| Goods | Which ones | How many |
| --- | --- | --- |
| Raws, in bundles of one raw | Every raw of the tiers the team has reached | As many as the team wants |
| Finished parts | The components of the first stocks, drawn at random | A few places, each with a piece or two |
| Helpers | One that the team could make itself, drawn at random: only once the Spirit Stand is researched | One place, with a piece or two |
| A larger backpack | The next step ([M_Inventory_Player › A Larger Backpack](../Inventory/M_Inventory_Player.md#a-larger-backpack)) | Each step once |

- **The merchant is where raws come from** until the realms are back. That is why they never sell out.
- **Finished parts are plain:** of the first stock of their kind, Standard, without a modifier. Better ones the team makes itself, by hand ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)).
- **Both halves of a weapon together cost about what a plain letter pays.** Buying saves time and earns nothing.

## New Goods

- **New goods come at a fixed interval.** Parts and helpers that are left are taken away, and others take their places. Time passes only while the workshop is open, so leaving and coming back brings no new goods.
- **What is sold out** stays empty until then.
- **Any offer may be cheaper by chance,** the raws too. The discount holds until the next goods come. The larger backpack never has one.
- **When a tier is reached** its raws are there at once, for the full price.

## Buying

- **Any player can buy,** and the gold is the team's ([M_Currencies](M_Currencies.md)).
- **What is bought goes into the backpack of the player who buys it.** With no room for all of it nothing is bought.
- **One press buys one piece:** a bundle, a part or a helper.

## A Free Bundle

A team must not get stuck without gold and without raws.

- **A team that cannot pay for the raws of a sword finds a gift on the stall:** a bundle of each raw that a plain sword needs, for nothing. One player takes all of it at once, and needs room for it.
- **There is one until the next goods come.** So it helps a poor team back on its feet and is no way to live.

## Player Input

A press at the stall opens the window. Buying is one press for each piece ([UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md)).

## Tunable Parameters

Values: [Progression › Void Merchant](../../06_Balancing/Progression.md#void-merchant), [Goods](../../06_Balancing/Progression.md#goods)

| Parameter | Meaning |
| --- | --- |
| Time until new goods | How long an offer stands |
| Places | How many parts and helpers there are at a time |
| Pieces | How many of each |
| Bundle | How many units of a raw are sold together |
| Discount | How often and how much cheaper |
| Price | For each of the goods |

## Edge Cases

- **Two players buy the last piece at the same moment:** the first one gets it, and the other pays nothing.
- **New goods come while a player presses:** nothing is bought for another price than the one the player saw.
- **The gift goes** as soon as the team has gold enough, and comes back when it has not, if nobody has taken it meanwhile.

## Feedback

- **Everybody hears** that new goods are there, and whether something is cheaper; what was bought, and by whom ([UI_Messages](../../05_UI/Hud/UI_Messages.md)).
- **A sign above the stall** counts down ([UI_Merchant_Marker](../../05_UI/World/UI_Merchant_Marker.md)).

## UI

- [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../../05_UI/World/UI_Merchant_Marker.md), [UI_Messages](../../05_UI/Hud/UI_Messages.md)

## Dependencies

- [M_Currencies](M_Currencies.md): the gold.
- [M_Research](M_Research.md): decides which goods can come.
- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack that takes what is bought, and grows.
- [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md): the stall.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)
- [M_Commission_Criteria](../Orders/M_Commission_Criteria.md): a letter asks only for raws that the merchant sells.

## Open Questions

- When realms bring raws home: does the merchant go on selling all of them, or only a few at a time? Endless raws would make an expedition less worth while.
- Should the merchant also sell what can't be made, such as looks for the workshop?

---
id: M_Void_Merchant
type: mechanic
system: Progression
status: Draft
---

# The Void Merchant

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Market_Module › Technical Specifications](../../../Technical_Design/Market/_Market_Module.md#technical-specifications)

## Summary

A stall in the workshop sells a few goods for the team's gold. The goods change every few minutes, and some of them are cheaper for a while.

## Rules

1. The stall has a fixed number of places: most for ingredients, some for finished parts, one for a helper. Every delivery fills them at random with different goods.
2. Each offer has a limited stock. What is sold out stays empty until the next delivery.
3. New goods come at a fixed interval. Whatever is left is taken away.
4. Every offer may be cheaper by chance. The discount holds until the next delivery.
5. The merchant brings only what the team can use: raws of the tiers the team has reached ([M_Research](M_Research.md)), components of the first stocks, and a helper only while a void room is open and has a place for one more.
6. Any player can buy. The price is paid from the shared treasury.
7. Finished parts are plain: the first stock of their kind, of Standard quality, without a modifier. What the tree has to offer the team makes itself. Better parts are made by hand ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)).
8. Both halves of a weapon together cost about what a plain commission pays. Buying saves time and earns nothing.
9. The stall and its remaining time are saved. Time passes only while the workshop is open, so leaving and coming back brings no new goods.
10. Bought parts wait on the counter until somebody takes them, also after the team has left the game and come back.

| Goods | Where they go |
| --- | --- |
| Ingredients, in bundles of one raw resource | Onto the shelves of the workshop |
| Finished parts | Onto one end of the counter, from where players pick them up; the stall itself stays usable from the middle |
| Imp ([Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md)) | Into the void room |

## Player Input

Interact at the stall opens the screen. Buying is one press per piece.

## Tunable Parameters

Values: [Progression › Void Merchant](../../06_Balancing/Progression.md#void-merchant)

| Parameter | Meaning |
| --- | --- |
| Delivery interval | Time until new goods come |
| Places per kind | How a delivery is mixed |
| Stock range | Pieces per offer |
| Discount chance and steps | How often and how much cheaper |
| Price and tier | Per goods |

## Edge Cases

- **Two players buy the last piece:** the first one gets it; the other sees "Sold out".
- **New goods arrive while a player presses Buy:** nothing is bought at a price the player didn't see.
- **The void room fills up** through a finished contract: the imp on the stall can't be bought any more.
- **A player takes a bought part and puts it down again:** it is an ordinary item now, also on the counter, and is not saved.
- **Nobody buys:** nothing happens. The merchant never asks for anything.

## Feedback

- **New goods:** a message to everyone, with a hint if something is cheaper.
- **Sale:** the sound of coins and a message that names the goods, for everyone.
- **Waiting:** the sign above the stall counts down.

## UI

- [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md)

## Dependencies

- [M_Currencies](M_Currencies.md): gold.
- [M_Research](M_Research.md): decides which goods can come.
- [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md): the stall.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Open Questions

- Does buying ingredients make expeditions less attractive? If so: smaller stock before higher prices.
- Should the merchant also sell what can't be made, such as looks for the workshop?

---
id: UI_Void_Merchant
type: ui
category: Screens
status: Draft
---

# Void Merchant

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_Market_Module › Screen](../../../Technical_Design/Market/_Market_Module.md#screen)

## Purpose

Shows everything on the stall at once, so a player decides in a few seconds. Opens at the stall; the game goes on behind it.

## Mockup

![Mockup](UI_Void_Merchant_Mockup.png)

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Gold | Label | The shared treasury | [M_Currencies](../../02_Systems/Progression/M_Currencies.md) |
| Offers | Panel with one widget per offer | Name, where it goes or its quality, pieces left, price | [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md) |
| Discount | Badge | The discount; the old price is struck through beside the new one | [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md) |
| Buy | Button per offer | Buys one piece | [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md) |
| Timer | Label | Time until new goods come | [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md) |
| Close | Button | Back to the game | — |

## States

| State | Look |
| --- | --- |
| Can be bought | Button lit |
| Too expensive, sold out, no place for it | Button dark, the reason in red beside it |
| New goods arrive | The list changes at once |
| Nothing on the stall | One line of text |

## Input & Navigation

Interact opens it. Close, Escape or the gamepad's Start button closes it.

When the selected goods sell out, nothing is selected until the next step in a direction. So a press meant for them never buys something else.

## Feedback

Coins and a message for every sale, also for the teammates.

## Used By

- [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md), [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md)

## Open Questions

- Icons of the goods: wait for the UI style.

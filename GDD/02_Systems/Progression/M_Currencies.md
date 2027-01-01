---
id: M_Currencies
type: mechanic
system: Progression
status: Draft
---

# Currencies

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module › The Treasury](../../../Technical_Design/Progression/_Progression_Module.md#the-treasury)

## Summary

What the team earns with its work: gold, which buys stations, raws and more, and reputation, which decides who writes.

## The Two Currencies

| Currency | Earned from | Lost by | Good for |
| --- | --- | --- | --- |
| **Gold** | Letters that are fulfilled ([M_Letter_Flow › Pay](../Orders/M_Letter_Flow.md#pay)) | What is built or bought. Taking a building down gives it back | Stations ([M_Station_Building › What Building Costs](../Building/M_Station_Building.md#what-building-costs)); the goods of the merchant and a larger backpack ([M_Void_Merchant](M_Void_Merchant.md)) |
| **Reputation** | Letters that are fulfilled | Letters that are missed, and weapons that a strict client rejects | More clients write ([Orders › Clients](../../06_Balancing/Orders.md#clients)) |

- **Both belong to the team.** There is one treasury, and nobody has gold of their own. A player who joins late shares what is there; one who leaves takes nothing.
- **Reputation is never spent.** It is a threshold: which clients write by it is told in [M_Letter_Flow › Arrival](../Orders/M_Letter_Flow.md#arrival).
- **Neither falls below zero.** What costs more gold than there is cannot be bought, and a team that has no reputation yet loses nothing by its first mistakes.
- **A new workshop begins with none of either.** They are saved with it ([M_Workshop_Save](M_Workshop_Save.md)).

## UI

- [UI_Treasury](../../05_UI/Hud/UI_Treasury.md): both amounts, on the HUD.
- [UI_Messages](../../05_UI/Hud/UI_Messages.md): what was earned or lost, and by which letter.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md)
- [M_Station_Building](../Building/M_Station_Building.md): most stations cost gold.
- [M_Void_Merchant](M_Void_Merchant.md), [M_Inventory_Player › A Larger Backpack](../Inventory/M_Inventory_Player.md#a-larger-backpack): what gold is spent on.
- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Waits for Later Steps

What the design of currencies holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **What else gold buys:** Magic Doors ([M_Door_Purchase](../Exploration/M_Door_Purchase.md)) and void rooms, with Exploration.
- **Emergency Tokens,** earned from the SOS Dispatch and spent on instant help in the workshop: with the first thing they can be spent on.
- **Blueprints and catalysts,** which the Arcane Academy and the Eccentric Collectors give beside their pay: with Endgame, which gives both something to be for.

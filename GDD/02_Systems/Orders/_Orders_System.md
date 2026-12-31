---
id: _Orders_System
type: system
status: Draft
---

# Orders System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Orders](../../06_Balancing/Orders.md) · **Technical:** [_Orders_Module](../../../Technical_Design/Orders/_Orders_Module.md)

## Overview

Clients write letters that say which weapon they want and by when. The team makes it, sends it off and is paid in gold and reputation, or misses the letter and loses reputation. This is what the workshop works for: it turns what the stations can make into something to decide about. Purpose and experience goals are in [F01_Commissions](../../01_Features/F01_Commissions.md); the clients themselves are entities in [_Client_Roster](../../03_Entities/NPCs/Clients/_Client_Roster.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Letter_Flow](M_Letter_Flow.md) | A letter arrives, is answered or missed, and pays | Draft |
| [M_Commission_Criteria](M_Commission_Criteria.md) | What a letter can ask for | Draft |

## Interactions

The client decides what a letter asks for, how long it waits, what it pays and what a failure costs. [M_Letter_Flow](M_Letter_Flow.md) judges a weapon by the criteria of [M_Commission_Criteria](M_Commission_Criteria.md) and pays into the treasury of [M_Currencies](../Progression/M_Currencies.md). Reputation in turn decides which clients write.

## Shared State

- **The letters on the board** (owned by [M_Letter_Flow](M_Letter_Flow.md)): the same for every player, and a player who joins late sees them all.

## UI

- [UI_Letter_Commission_Board](../../05_UI/Screens/UI_Letter_Commission_Board.md), [UI_Mailbox_Marker](../../05_UI/World/UI_Mailbox_Marker.md), [UI_Pinned_Letter](../../05_UI/Hud/UI_Pinned_Letter.md), [UI_Messages](../../05_UI/Hud/UI_Messages.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). What each mechanic waits for is in its own doc.

- **The letter guarantee:** what a letter on the board needs appears in a realm that can give it ([M_Node_Spawning](../Exploration/M_Node_Spawning.md), [M_Mob_Spawning](../Exploration/M_Mob_Spawning.md)). With Exploration.
- **Contracts:** big orders of equal weapons that only a factory can serve ([Prototype_Void_Factory](../../../Development_Phases/Prototype_Void_Factory.md)). With the void rooms, in Exploration.
